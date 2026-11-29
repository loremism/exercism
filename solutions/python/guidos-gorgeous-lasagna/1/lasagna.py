
"""Functions used in preparing Guido's gorgeous lasagna."""

EXPECTED_BAKE_TIME = 40
PREPARATION_TIME = 2


def bake_time_remaining(elapsed_bake_time):
    """Calculate the bake time remaining.

    Parameters:
        elapsed_bake_time (int): The baking time already elapsed.

    Returns:
        int: The remaining bake time in minutes.
    """
    time_remaining = EXPECTED_BAKE_TIME - elapsed_bake_time
    return time_remaining


def preparation_time_in_minutes(numbers_of_layers):
    """Calculate the preparation time in minutes."""
    preparation_time = PREPARATION_TIME * numbers_of_layers
    return preparation_time


def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """Calculate the total elapsed time in minutes."""
    preparation_time = preparation_time_in_minutes(number_of_layers)
    total_time = preparation_time + elapsed_bake_time
    return total_time
