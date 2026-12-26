class HomunQLError(Exception):
    pass


class LexError(HomunQLError):
    pass


class ParseError(HomunQLError):
    pass


class SchemaError(HomunQLError):
    pass


class CodegenError(HomunQLError):
    pass


class SemaError(HomunQLError):
    pass
