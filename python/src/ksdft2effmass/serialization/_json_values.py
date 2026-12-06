"""Plain JSON value trees shared by the scientific codec and its payload converter."""

type JsonScalar = None | bool | int | float | str
type JsonValue = JsonScalar | list[JsonValue] | dict[str, JsonValue]
