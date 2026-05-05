from enum import Enum


class EmploymentType(str, Enum):
    """Which employment type?"""
    SALARIED = "salaried"
    SELF_EMPLOYED = "self_employed"


class ResidencyType(str, Enum):
    """Which residence type?"""
    RESIDENT = "resident"
    NON_RESIDENT = "non_resident"

class ProfileType(str, Enum):
    """Who is the applicant?"""
    SALARIED_RESIDENT = "salaried_resident"
    SALARIED_NON_RESIDENT = "salaried_non_resident"


class ProductClassification(str, Enum):
    """What kind of mortgage product?"""
    CONVENTIONAL = "conventional"
    ISLAMIC = "islamic"


class BankCode(str, Enum):
    """Which bank is the application for?"""
    CBD = "cbd"
    DIB = "dib"
    ENBD = "enbd"