class BookNotAvailableError(Exception):
    pass


class BookAlreadyIssuedError(Exception):
    pass


class MemberNotFoundError(Exception):
    pass


class InvalidBookIDError(Exception):
    pass


class InvalidMemberIDError(Exception):
    pass


class BookNotIssuedError(Exception):
    pass