import pytest

from src.bank_account import BankAccount, InsufficientFunds


@pytest.fixture
def account():
    return BankAccount("Gowtham", 100)


def test_opening_balance_is_reported(account):
    assert account.balance == 100


def test_owner_whitespace_is_trimmed():
    assert BankAccount("  Gowtham ", 10).owner == "Gowtham"


@pytest.mark.parametrize(
    "owner",
    ["", "   ", None],
    ids=["empty", "blank", "none"]
)
def test_blank_owner_rejected(owner):
    with pytest.raises(ValueError, match="owner is required"):
        BankAccount(owner, 10)


def test_negative_opening_balance_rejected():
    with pytest.raises(
        ValueError,
        match="opening balance cannot be negative"
    ):
        BankAccount("Gowtham", -1)


def test_negative_overdraft_limit_rejected():
    with pytest.raises(
        ValueError,
        match="overdraft limit cannot be negative"
    ):
        BankAccount("Gowhtam", 10, overdraft_limit=-5)

@pytest.fixture
def overdraft_account():
    return BankAccount("Bo", 100, overdraft_limit=200)


# Deposit tests

def test_deposit_increases_balance_and_returns_it(account):
    assert account.deposit(50) == 150
    assert account.balance == 150


@pytest.mark.parametrize(
    "amount", [0, -1, -0.01],
    ids=["zero", "negative", "tiny-negative"]
)
def test_deposit_rejects_non_positive(account, amount):
    with pytest.raises(ValueError, match="deposit amount must be positive"):
        account.deposit(amount)
    assert account.balance == 100


# Withdrawal tests

def test_withdraw_decreases_balance_and_returns_it(account):
    assert account.withdraw(40) == 60
    assert account.balance == 60


@pytest.mark.parametrize("amount", [0, -5], ids=["zero", "negative"])
def test_withdraw_rejects_non_positive(account, amount):
    with pytest.raises(ValueError, match="withdrawal amount must be positive"):
        account.withdraw(amount)
    assert account.balance == 100


def test_withdraw_beyond_balance_raises_insufficient_funds(account):
    with pytest.raises(InsufficientFunds):
        account.withdraw(100.01)
    assert account.balance == 100


def test_withdrawing_exactly_the_balance_is_allowed(account):
    assert account.withdraw(100) == 0


# Overdraft tests

def test_overdraft_allows_a_negative_balance(overdraft_account):
    assert overdraft_account.withdraw(250) == -150
    assert overdraft_account.balance == -150


def test_withdrawing_exactly_balance_plus_overdraft_is_allowed(overdraft_account):
    assert overdraft_account.withdraw(300) == -200


def test_withdrawing_one_past_the_overdraft_limit_raises(overdraft_account):
    with pytest.raises(InsufficientFunds):
        overdraft_account.withdraw(300.01)


# Transfer tests

def test_transfer_moves_money_both_ways(account):
    other = BankAccount("Bo", 10)

    account.transfer_to(other, 40)

    assert account.balance == 60
    assert other.balance == 50


def test_transfer_to_self_is_rejected(account):
    with pytest.raises(ValueError, match="same account"):
        account.transfer_to(account, 10)

    assert account.balance == 100


def test_failed_transfer_leaves_both_accounts_untouched(account):
    other = BankAccount("Bo", 10)

    with pytest.raises(InsufficientFunds):
        account.transfer_to(other, 500)

    assert (account.balance, other.balance) == (100, 10)


# Interest tests

def test_interest_is_rounded_to_two_decimal_places():
    account = BankAccount("Asha", 333.33)

    assert account.apply_interest(0.1) == 366.66


def test_interest_is_not_charged_on_an_overdrawn_account(overdraft_account):
    overdraft_account.withdraw(250)

    assert overdraft_account.apply_interest(0.1) == -150
    assert overdraft_account.balance == -150


def test_interest_on_a_zero_balance_is_a_no_op():
    account = BankAccount("Asha", 0)

    assert account.apply_interest(0.5) == 0
    assert account.history() == []


def test_negative_interest_rate_rejected(account):
    with pytest.raises(ValueError, match="rate cannot be negative"):
        account.apply_interest(-0.1)


# Transaction history tests

def test_history_records_each_operation_in_order(account):
    account.deposit(50)
    account.withdraw(20)

    assert account.history() == [
        ("deposit", 50.0),
        ("withdraw", 20.0)
    ]


def test_history_returns_a_copy_that_cannot_corrupt_the_account(account):
    account.deposit(50)

    snapshot = account.history()
    snapshot.append(("forged", 999.0))

    assert account.history() == [("deposit", 50.0)]