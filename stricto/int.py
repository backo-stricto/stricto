# pylint: disable=duplicate-code
"""
Module providing the Int() Class
"""

import warnings

from .generic import GenericType
from .error import STypeError, SConstraintError
from .kparse import Kparse
from .toolbox import get_content

KPARSE_MODEL = {
    "min|minimum": int,
    "max|maximum": int,
}


class Int(GenericType):
    """
    A Int type
    """

    def __init__(self, **kwargs):
        """
        available arguments

        min : minimal value
        max : maximal value

        """
        options = Kparse(kwargs, KPARSE_MODEL)

        GenericType.__init__(self, **kwargs)

        self._min = options.get("min")
        self._max = options.get("max")

        # display some warning
        if self._min or self._max:
            if self._not_none is False and self._default is None:
                warnings.warn(
                    "Min or max without a default or a require is not a good idea.",
                    SyntaxWarning,
                )

    def get_schema(self):
        """Return meta information for a float

        :param self: Description
        :return: :func:`GenericType.get_schema`

        :rtype: dict

        :meta private:
        """
        a = GenericType.get_schema(self)
        a["min"] = get_content(self._min)
        a["max"] = get_content(self._max)
        return a

    def check_type(
        self,
        value,
    ):
        if isinstance(value, (int, Int)):
            return True

        raise STypeError(
            '{0}: Must be a int ("{value}")', self.path_name(), value=value
        )

    def check_constraints(self, value):

        GenericType.check_constraints(self, value)

        if self._min is not None:
            if value is None or value < self._min:
                raise SConstraintError(
                    '{0}: Must be above Minimal ("{value}")',
                    self.path_name(),
                    value=value,
                )
        if self._max is not None:
            if value is None or value > self._max:
                raise SConstraintError(
                    '{0}: Must be below Maximal ("{value}")',
                    self.path_name(),
                    value=value,
                )
        return True
