class DicomLiteError(Exception):
    """业务异常基类"""
    pass


class NotFoundError(DicomLiteError):
    pass


class DuplicateError(DicomLiteError):
    pass


class InvalidDicomError(DicomLiteError):
    pass


class FileTooLargeError(DicomLiteError):
    pass
