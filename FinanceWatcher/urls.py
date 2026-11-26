"""
URL configuration for FinanceWatcher project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path

from app.views import (
    addresses,
    bills,
    brands,
    dashboard,
    groups,
    recurrent_payments,
    bill_templates,
    brands,
    dashboard,
    groups,
    test
)

urlpatterns = [
    path('', dashboard.dashboard, name="dashboard"),

    path("admin/", admin.site.urls),
    path("bills", bills.bills, name="bills"),
    path("bill/new", bills.CreateBillView.as_view(), name="create_bill"),
    path("bill/<int:bill_id>", bills.EditBillView.as_view(), name="edit_bill"),
    path("bill/<int:bill_id>/preview", bills.preview, name="preview_bill"),

    path("bill-templates", bill_templates.BillTemplateListView.as_view(), name="bill_templates"),
    path("bill-templates/<int:template_id>", bill_templates.BillTemplateDetailView.as_view(), name="bill_template"),

    path("groups", groups.GroupsView.as_view(), name="groups"),
    path("group/<int:group_id>", groups.EditGroupView.as_view(), name="edit_group"),

    path("brands", brands.BrandListView.as_view(), name="brands"),
    path("brands/search", brands.search, name="search_brands"),
    path("brands/<int:brand_id>", brands.BrandDetailView.as_view(), name="brand_details"),
    path("brands/<int:brand_id>/addresses", brands.BrandAddressesListView.as_view(), name="brand_addresses"),
    path("brands/<int:brand_id>/assign-addresses", brands.assign_addresses, name="assign_addresses"),
    path("brands/<int:brand_id>/unassign-address", brands.unassign_address, name="unassign_address"),
    path("brands/<int:brand_id>/delete-address", brands.delete_address, name="delete_address"),
    path("brands/edit-brand-address/<int:brand_address_id>", brands.update_address, name="edit-brand-address-association"),

    path("addresses", addresses.get_all, name="addresses"),
    path("address", addresses.create, name="create_address"),
    path("addresses/search", addresses.search, name="search_addresses"),
    path("address/<int:address_id>", addresses.EditAddress.as_view(), name="edit_address"),

    path("recurrent_payments", recurrent_payments.RecurrentPaymentListView.as_view(), name="recurrent_payments"),
    path("recurrent_payment/<int:recurrent_payment_id>", recurrent_payments.RecurrentPaymentDetailView.as_view(), name="recurrent_payment"),
    path("recurrent_payment/<int:recurrent_payment_id>/change", recurrent_payments.change_recurrent_payment_price, name="change_recurrent_payment_price"),
    path("recurrent_payment/<int:recurrent_payment_id>/cancel", recurrent_payments.cancel_recurrent_payment, name="cancel_recurrent_payment"),

    # Admin
    path("test/bugsink", test.bugsink, name="admin_bugsink_test"),

    # API Endpoints
    path("api/groups", groups.list_all, name="all_groups"),
    path("api/brands", brands.get_all, name="all_brands")
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)