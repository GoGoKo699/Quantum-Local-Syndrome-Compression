#!/usr/bin/env python3
"""Exhaustive finite checks for toric syndrome compression."""

from collections import defaultdict
from dataclasses import dataclass
from itertools import combinations, product
from random import Random


def xor_all(values):
    result = 0
    for value in values:
        result ^= value
    return result


class ToricChecks:
    def __init__(self, side):
        self.side = side
        self.size = side * side
        self.stars = tuple(
            self.edge(0, x, y) | self.edge(0, x - 1, y)
            | self.edge(1, x, y) | self.edge(1, x, y - 1)
            for y in range(side) for x in range(side)
        )
        self.plaquettes = tuple(
            self.edge(0, x, y) | self.edge(0, x, y + 1)
            | self.edge(1, x, y) | self.edge(1, x + 1, y)
            for y in range(side) for x in range(side)
        )

    def site(self, x, y):
        return (y % self.side) * self.side + x % self.side

    def edge(self, axis, x, y):
        return 1 << (axis * self.size + self.site(x, y))

    def neighbors(self, check):
        y, x = divmod(check, self.side)
        return (
            self.site(x - 1, y), self.site(x + 1, y),
            self.site(x, y - 1), self.site(x, y + 1),
        )

    def edge_defects(self, edge_index):
        axis, site = divmod(edge_index, self.size)
        y, x = divmod(site, self.side)
        if axis == 0:
            return {site, self.site(x + 1, y)}, {site, self.site(x, y - 1)}
        return {site, self.site(x, y + 1)}, {site, self.site(x - 1, y)}

    def coloring(self):
        colors = {}
        for check in range(self.size):
            used = {colors[neighbor] for neighbor in self.neighbors(check)
                    if neighbor in colors}
            colors[check] = next(color for color in range(5) if color not in used)
        for check in colors:
            assert all(colors[check] != colors[other] for other in self.neighbors(check))
        return colors


def sign_bit(pauli_support, error_support):
    return (pauli_support & error_support).bit_count() % 2


def measured_word(row_supports, error_support):
    return sum(sign_bit(row, error_support) << bit for bit, row in enumerate(row_supports))


def check_css(toric):
    assert xor_all(toric.stars) == xor_all(toric.plaquettes) == 0
    for star in toric.stars:
        assert star.bit_count() == 4
        assert all(sign_bit(star, plaquette) == 0 for plaquette in toric.plaquettes)
    assert all(plaquette.bit_count() == 4 for plaquette in toric.plaquettes)

    for edge_index in range(2 * toric.size):
        edge = 1 << edge_index
        for checks, expected in zip(
            (toric.stars, toric.plaquettes), toric.edge_defects(edge_index)
        ):
            assert {index for index, row in enumerate(checks) if sign_bit(row, edge)} == expected


@dataclass(frozen=True)
class GroupMeter:
    sites: tuple
    presence: int
    digits: tuple


def tile_groups(toric, colors, tile_side):
    groups = defaultdict(list)
    for check in range(toric.size):
        y, x = divmod(check, toric.side)
        groups[y // tile_side, x // tile_side, colors[check]].append(check)
    return groups.values()


def compile_meters(check_supports, groups):
    meters = []
    for sites in groups:
        presence = xor_all(check_supports[site] for site in sites)
        digits = tuple(
            xor_all(check_supports[site] for label, site in enumerate(sites) if label & (1 << bit))
            for bit in range((len(sites) - 1).bit_length())
        )
        meters.append(GroupMeter(tuple(sites), presence, digits))
    return meters


def read_sector(meters, error_support):
    defects = set()
    extra_reads = 0
    for meter in meters:
        if sign_bit(meter.presence, error_support):
            label = measured_word(meter.digits, error_support)
            assert label < len(meter.sites)
            defects.add(meter.sites[label])
            extra_reads += len(meter.digits)
    return defects, extra_reads


def check_single_faults():
    cases = 0
    for side in range(4, 17):
        toric = ToricChecks(side)
        check_css(toric)
        colors = toric.coloring()
        for tile_side in range(1, side + 1):
            groups = tile_groups(toric, colors, tile_side)
            star_meters = compile_meters(toric.stars, groups)
            plaquette_meters = compile_meters(toric.plaquettes, groups)
            assert read_sector(star_meters, 0) == (set(), 0)
            assert read_sector(plaquette_meters, 0) == (set(), 0)
            for edge_index in range(2 * toric.size):
                edge = 1 << edge_index
                star_defects, star_reads = read_sector(star_meters, edge)
                plaquette_defects, plaquette_reads = read_sector(plaquette_meters, edge)
                expected_stars, expected_plaquettes = toric.edge_defects(edge_index)
                for pauli in ("X", "Y", "Z"):
                    stars = star_defects if pauli in ("Y", "Z") else set()
                    plaquettes = plaquette_defects if pauli in ("X", "Y") else set()
                    expected = (
                        expected_stars if pauli != "X" else set(),
                        expected_plaquettes if pauli != "Z" else set(),
                    )
                    assert (stars, plaquettes) == expected
                    cases += 1
                assert star_reads + plaquette_reads <= 4 * (tile_side * tile_side - 1).bit_length()
    return cases


def sparse_masks(width, max_weight):
    for weight in range(max_weight + 1):
        for indices in combinations(range(width), weight):
            yield sum(1 << index for index in indices)


def check_zero_branch():
    toric = ToricChecks(8)
    locations = ((0, 0), (2, 0), (4, 0), (6, 0), (0, 1), (2, 1), (4, 1))
    edges = [toric.edge(0, x, y) for x, y in locations]
    first_stars = [toric.stars[toric.site(x, y)] for x, y in locations]
    matrices = 0
    collisions = 0
    for width in range(2, len(edges) + 1):
        errors = tuple(sparse_masks(width, 2))
        physical = {
            error: xor_all(edges[index] for index in range(width) if error & (1 << index))
            for error in errors
        }
        syndromes = {measured_word(toric.stars, data_error) for data_error in physical.values()}
        assert len(syndromes) == len(errors)
        for columns in product(range(4), repeat=width):
            matrices += 1
            single_signatures = (0, *columns)
            if len(set(single_signatures)) == len(single_signatures):
                continue
            first, second = next(
                (a, b) for b in range(width + 1) for a in range(b)
                if single_signatures[a] == single_signatures[b]
            )
            difference = ((1 << (first - 1)) if first else 0) ^ (1 << (second - 1))
            data_error = physical[difference]
            physical_rows = [
                xor_all(star for star, signature in zip(first_stars, columns)
                        if signature & (1 << row))
                for row in range(2)
            ]
            assert measured_word(physical_rows, data_error) == 0
            assert measured_word(toric.stars, data_error) != 0
            collisions += 1
    return matrices, collisions


def gf16_multiply(left, right):
    """Multiplication modulo x^4 + x + 1."""
    result = 0
    while right:
        if right & 1:
            result ^= left
        right >>= 1
        left <<= 1
        if left & 16:
            left ^= 0b10011
    return result


def hamming_encode(word):
    """Systematic shortened Hamming [12, 8, 3] word."""
    data_positions = (3, 5, 6, 7, 9, 10, 11, 12)
    positions = [position for bit, position in enumerate(data_positions) if word & (1 << bit)]
    parity = xor_all(positions)
    positions.extend(position for position in (1, 2, 4, 8) if parity & position)
    return sum(1 << (position - 1) for position in positions)


def compile_block(checks, columns, width):
    return tuple(
        xor_all(check for check, column in zip(checks, columns) if column & (1 << bit))
        for bit in range(width)
    )


def column_word(columns, mask):
    return xor_all(column for index, column in enumerate(columns) if mask & (1 << index))


def check_compressed_block():
    columns = [value | (gf16_multiply(gf16_multiply(value, value), value) << 4)
               for value in range(1, 16)]
    syndromes = tuple(sparse_masks(len(columns), 2))
    supports = tuple(sparse_masks(len(columns), 4))[1:]
    assert all(column_word(columns, mask) for mask in supports)

    ideal_signatures = {column_word(columns, mask): mask for mask in syndromes}
    assert len(ideal_signatures) == len(syndromes)
    terminal_signatures = {hamming_encode(word): mask for word, mask in ideal_signatures.items()}
    assert len(terminal_signatures) == len(syndromes)
    distance = min(hamming_encode(column_word(columns, mask)).bit_count() for mask in supports)
    assert distance == 3

    noisy_decode = {}
    for word, mask in terminal_signatures.items():
        for error in (0, *(1 << bit for bit in range(12))):
            observed = word ^ error
            assert observed not in noisy_decode
            noisy_decode[observed] = mask

    # Execute the physical Pauli products for both CSS sectors on a 3-by-5 tile.
    toric = ToricChecks(8)
    sites = [toric.site(x, y) for y in range(3) for x in range(5)]
    terminal_columns = [hamming_encode(column) for column in columns]
    for full_checks in (toric.stars, toric.plaquettes):
        checks = [full_checks[site] for site in sites]
        ideal_rows = compile_block(checks, columns, 8)
        terminal_rows = compile_block(checks, terminal_columns, 12)
        for edge_index in range(2 * toric.size):
            edge = 1 << edge_index
            mask = measured_word(checks, edge)
            ideal = measured_word(ideal_rows, edge)
            assert ideal_signatures[ideal] == mask
            terminal = measured_word(terminal_rows, edge)
            assert terminal == hamming_encode(ideal)
            for error in (0, *(1 << bit for bit in range(12))):
                assert noisy_decode[terminal ^ error] == mask
    return len(syndromes), distance, len(noisy_decode)


def moment_banks(width):
    """Nested Vandermonde parity rows for a finite tile over GF(16)."""
    assert 1 <= width <= 15
    powers = [1] * width
    rows = []
    for _ in range(2 * width):
        rows.extend(
            sum(1 << site for site, value in enumerate(powers) if value & (1 << bit))
            for bit in range(4)
        )
        powers = [gf16_multiply(value, label) for label, value in enumerate(powers, 1)]

    banks = []
    radius = 1
    previous = 0
    while True:
        count = 8 * radius
        candidates = tuple(sparse_masks(width, radius))
        decoder = {measured_word(rows[:count], candidate): candidate for candidate in candidates}
        assert len(decoder) == len(candidates)
        banks.append((tuple(rows[previous:count]), decoder))
        if radius == width:
            return tuple(banks)
        previous = count
        radius = min(2 * radius, width)


def read_fingerprinted_tile(measure, fingerprints, banks):
    screening_word = sum(measure(row) << index for index, row in enumerate(fingerprints))
    if not screening_word:
        return 0, len(fingerprints)

    read_count = 0
    word = 0
    for rows, decoder in banks:
        word |= sum(measure(row) << index for index, row in enumerate(rows)) << read_count
        read_count += len(rows)
        candidate = decoder.get(word)
        if candidate is not None and measured_word(fingerprints, candidate) == screening_word:
            return candidate, len(fingerprints) + read_count
    raise AssertionError("the final code radius must contain the true syndrome")


def check_fingerprints():
    masks_checked = 0
    for width in range(1, 9):
        banks = moment_banks(width)
        fingerprints = tuple(1 << site for site in range(width))
        for syndrome in range(1, 1 << width):
            detected = sum(sign_bit(row, syndrome) for row in range(1 << width))
            assert detected == 1 << (width - 1)
            masks_checked += 1 << width
            result, reads = read_fingerprinted_tile(
                lambda row: sign_bit(row, syndrome), fingerprints, banks,
            )
            assert result == syndrome
            assert reads <= len(fingerprints) + 16 * syndrome.bit_count()

    # The first two GF(16) moments of labels 1, 2 and 4 match the singleton 7.
    banks = moment_banks(7)
    truth = (1 << 0) | (1 << 1) | (1 << 3)
    wrong = 1 << 6

    def measure(row):
        return sign_bit(row, truth)

    assert read_fingerprinted_tile(measure, ((1 << 0) | wrong,), banks)[0] == wrong
    assert read_fingerprinted_tile(measure, (1 << 0,), banks)[0] == truth
    return masks_checked


def check_randomized_toric():
    """Run all two-fault patterns through actual small-torus Pauli products."""
    toric = ToricChecks(5)
    groups = tuple(tile_groups(toric, dict.fromkeys(range(toric.size), 0), 2))
    widths = {width: moment_banks(width) for width in {len(sites) for sites in groups}}
    random = Random(726481)
    attempts = 9
    range_limit = 4
    # Edge centers use doubled lattice coordinates.
    period = 2 * toric.side
    centers = tuple(
        (2 * x + (axis == 0), 2 * y + (axis == 1))
        for axis, y, x in product(range(2), range(toric.side), range(toric.side))
    )

    def distance(left, right):
        return sum(min(abs(x - y), period - abs(x - y)) for x, y in zip(left, right))

    compiled = []
    for checks in (toric.stars, toric.plaquettes):
        sector = []
        for sites in groups:
            support = tuple(checks[site] for site in sites)
            products = tuple(
                xor_all(check for index, check in enumerate(support) if row & (1 << index))
                for row in range(1 << len(sites))
            )
            for pauli_product in products:
                points = [point for edge, point in enumerate(centers) if pauli_product & (1 << edge)]
                assert all(distance(a, b) <= 2 * range_limit for a, b in combinations(points, 2))
            fingerprints = tuple(random.getrandbits(len(sites)) for _ in range(attempts))
            sector.append((support, products, fingerprints, widths[len(sites)]))
        compiled.append(sector)

    cases = misses = longest = 0
    for weight in range(3):
        for edge_indices in combinations(range(2 * toric.size), weight):
            edges = tuple(1 << index for index in edge_indices)
            for paulis in product((1, 2, 3), repeat=weight):
                fault_supports = tuple(
                    xor_all(edge for edge, pauli in zip(edges, paulis) if pauli & flag)
                    for flag in (1, 2)
                )
                reads = defects = 0
                correct = True
                for sector, error in zip(compiled, fault_supports):
                    for checks, products, fingerprints, banks in sector:
                        expected = measured_word(checks, error)
                        actual, count = read_fingerprinted_tile(
                            lambda row: sign_bit(products[row], error), fingerprints, banks,
                        )
                        defects += expected.bit_count()
                        reads += count
                        correct &= (expected == actual)
                assert defects <= 4 * weight
                assert reads <= len(compiled) * len(groups) * attempts + 16 * defects
                cases += 1
                misses += not correct
                longest = max(longest, reads)
    return cases, misses, longest


def main():
    print(f"CSS and two-stage readout: {check_single_faults():,} single-Pauli cases passed.")
    matrices, collisions = check_zero_branch()
    print(f"Zero branch: {matrices:,} matrices, {collisions:,} verified nonzero collisions.")
    syndromes, distance, transcripts = check_compressed_block()
    print(f"Compressed block: {syndromes} syndromes in 8 bits; 12-bit terminal distance {distance}; "
          f"{transcripts:,} distinct transcripts with at most one flipped bit.")
    print(f"Random fingerprints: {check_fingerprints():,} mask/syndrome pairs checked.")
    cases, misses, longest = check_randomized_toric()
    print(f"Randomized torus: {cases:,} input faults with a fixed seed; {misses:,} misses; "
          f"at most {longest} queries.")


if __name__ == "__main__":
    main()
    import verify_noisy_readout
    verify_noisy_readout.main()
