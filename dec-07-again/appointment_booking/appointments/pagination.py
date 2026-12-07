from rest_framework.pagination import PageNumberPagination


class DoctorPagination(PageNumberPagination):
    page_size = 5
    page_size_query_param = "page_size"
    max_page_size = 50


class PatientPagination(PageNumberPagination):
    page_size = 5
    page_size_query_param = "page_size"
    max_page_size = 50


class AppointmentPagination(PageNumberPagination):
    page_size = 5
    page_size_query_param = "page_size"
    max_page_size = 50


class SlotPagination(PageNumberPagination):
    page_size = 5
    page_size_query_param = "page_number"
    max_page_size = 50
