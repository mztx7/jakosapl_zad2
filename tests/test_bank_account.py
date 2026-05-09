import pytest

from app.bank_account import BankAccount


@pytest.fixture
def account_with_balance() -> BankAccount:
    return BankAccount("Jan", 100)


def test_create_account_with_default_balance() -> None:
    # Arrange & Act
    account = BankAccount("Jan")

    # Assert
    assert account.balance == 0.0


def test_create_account_with_initial_balance() -> None:
    # Arrange & Act
    account = BankAccount("Jan", 100)

    # Assert
    assert account.balance == 100


def test_create_account_with_negative_balance_raises() -> None:
    # Arrange & Act & Assert
    with pytest.raises(
        ValueError,
        match="Saldo początkowe nie może być ujemne",
    ):
        BankAccount("Jan", -10)


@pytest.mark.parametrize("amount", [10, 50, 100])
def test_deposit_increases_balance(
    account_with_balance: BankAccount,
    amount: float,
) -> None:
    # Arrange
    initial_balance = account_with_balance.balance

    # Act
    account_with_balance.deposit(amount)

    # Assert
    assert account_with_balance.balance == initial_balance + amount


def test_deposit_negative_amount_raises() -> None:
    # Arrange
    account = BankAccount("Jan", 100)

    # Act & Assert
    with pytest.raises(
        ValueError,
        match="Kwota wpłaty musi być dodatnia",
    ):
        account.deposit(-10)


def test_deposit_zero_raises() -> None:
    # Arrange
    account = BankAccount("Jan", 100)

    # Act & Assert
    with pytest.raises(
        ValueError,
        match="Kwota wpłaty musi być dodatnia",
    ):
        account.deposit(0)


def test_withdraw_decreases_balance(
    account_with_balance: BankAccount,
) -> None:
    # Act
    account_with_balance.withdraw(30)

    # Assert
    assert account_with_balance.balance == 70


def test_withdraw_more_than_balance_raises(
    account_with_balance: BankAccount,
) -> None:
    # Act & Assert
    with pytest.raises(
        ValueError,
        match="Brak wystarczających środków",
    ):
        account_with_balance.withdraw(200)


def test_withdraw_negative_amount_raises() -> None:
    # Arrange
    account = BankAccount("Jan", 100)

    # Act & Assert
    with pytest.raises(
        ValueError,
        match="Kwota wypłaty musi być dodatnia",
    ):
        account.withdraw(-10)


def test_transfer_moves_money_between_accounts() -> None:
    # Arrange
    account_a = BankAccount("Jan", 100)
    account_b = BankAccount("Anna", 0)

    # Act
    account_a.transfer(account_b, 50)

    # Assert
    assert account_a.balance == 50
    assert account_b.balance == 50


def test_repr_returns_correct_string() -> None:
    # Arrange
    account = BankAccount("Jan", 100)

    # Act
    result = repr(account)

    # Assert
    assert result == "BankAccount(owner='Jan', balance=100)"
