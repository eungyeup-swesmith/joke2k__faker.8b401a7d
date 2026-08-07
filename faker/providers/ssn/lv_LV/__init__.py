import datetime

from .. import Provider as SsnProvider


class Provider(SsnProvider):

    @staticmethod
    def _get_century_code(year: int) -> int:
        """Returns the century code for a given year"""
        if 2000 <= year < 3000:
            code = 2
        elif 1900 <= year < 2000:
            code = 1
        elif 1800 <= year < 1900:
            code = 0
        else:
            raise ValueError("SSN do not support people born before the year 1800 or after the year 2999")
        return code

    """
    A Faker provider for the Latvian VAT IDs
    """

    vat_id_formats = ("LV###########",)

    def vat_id(self) -> str:
        """
        http://ec.europa.eu/taxation_customs/vies/faq.html#item_11
        :return: a random Latvian VAT ID
        """

        return self.bothify(self.random_element(self.vat_id_formats))
