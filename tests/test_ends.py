"""Visits to the ends (#127): the move counter and the shortest detour."""

from core.ends import EndCounter, allowed_ends, choose_end


def test_counter_counts_moves_and_restarts_at_an_end():
    counter = EndCounter()
    for _ in range(4):
        counter.moved()
    assert counter.count == 4 and counter.due(4) and not counter.due(5)
    counter.reached_end()
    assert counter.count == 0 and not counter.due(4)


def test_a_limit_of_zero_never_asks_for_a_visit():
    counter = EndCounter(99)
    assert not counter.due(0)


def test_first_start_is_zero_and_storage_survives_bad_data():
    assert EndCounter.from_dict(None).count == 0
    assert EndCounter.from_dict({"count": "x"}).count == 0
    assert EndCounter.from_dict(EndCounter(3).to_dict()).count == 3


def test_changes_are_reported_for_storage():
    seen = []
    counter = EndCounter(on_change=lambda: seen.append(counter.count))
    counter.moved()
    counter.reached_end()
    counter.reached_end()  # nothing changes at 0
    assert seen == [1, 0]


def test_choose_end_takes_the_shortest_route():
    both = allowed_ends(100)
    assert choose_end(25, 60, both) == 0  # 85 via closed, 115 via open
    assert choose_end(80, 90, both) == 100
    assert choose_end(100, 25, both) == 100  # 75 via the open end it is at, 125 via closed
    assert choose_end(50, 50, both) == 0  # a tie goes to the closed end


def test_open_end_is_left_out_below_a_maximum_and_closed_end_under_a_floor():
    assert allowed_ends(80) == {0}
    assert allowed_ends(100, closed_allowed=False) == {100}
    assert choose_end(80, 25, allowed_ends(80)) == 0
    assert choose_end(80, 25, allowed_ends(80, closed_allowed=False)) is None


def test_unknown_position_counts_only_the_way_to_the_target():
    assert choose_end(None, 90, allowed_ends(100)) == 100
