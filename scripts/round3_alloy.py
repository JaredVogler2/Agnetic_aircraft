"""NA3-004. Synthetic handoff interlock. No alloy measurement or OEM dimensions."""
from itertools import product


def handoff(early, records, latch, wrong_slot, stuck, wrong_input):
    # Distances in tenths of a millimetre. Early = shortfall at the hard stop.
    far_plane = 80
    actual_capture = (100 - early >= far_plane + 5) and latch
    # A stuck witness defeats both tip sensing and latch indication here.
    proof = stuck or actual_capture
    release = records and not wrong_slot and proof
    if not release:
        return "hold"
    if not actual_capture:
        return "unsafe release"
    if wrong_input:
        return "wrong input retained"
    return "captured"


def demo():
    flags = (False, True)
    grid = list(product(range(31), flags, flags, flags))
    good = [handoff(*case, False, False) for case in grid]
    assert set(good) == {"hold", "captured"}
    print(len(grid), "combinations,", good.count("captured"), "captured")
    for case in ((15, True, True, False, False, False),
                 (16, True, True, False, False, False),
                 (16, True, True, False, True, False),
                 (0, True, True, False, False, True)):
        print(case, handoff(*case))
    assert handoff(16, True, True, False, True, False) == "unsafe release"
    assert handoff(0, True, True, False, False, True) == "wrong input retained"


if __name__ == "__main__":
    demo()
