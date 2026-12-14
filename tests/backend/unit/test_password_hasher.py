from backend.services import PasswordHasher


def test_hash_password() -> None:
    hasher = PasswordHasher()
    password = "test"

    hashed_password = hasher.hash_password(password)

    assert hasher.compare(hashed_password, password), "Password does not match"

    assert not hasher.compare(hashed_password, "not_hashed_password")
