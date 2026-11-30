from main import kurang, tambah


def test_should_return_sum_when_two_numbers_are_given():
    # Arrange
    first_number = 1
    second_number = 2

    # Act
    result = tambah(first_number, second_number)

    # Assert
    assert result == 3


def test_should_return_difference_when_two_numbers_are_given():
    # Arrange
    first_number = 5
    second_number = 3

    # Act
    result = kurang(first_number, second_number)

    # Assert
    assert result == 2
