# core/urls.py

from django.urls import path
from .views import AccountCreateView, AccountListView, CreateUserView, CreateTokenView, ManageAccountView, DepositView, WithdrawView, TransferView, UserLookupView

app_name = 'core' # This helps Django distinguish app URLs

urlpatterns = [
    path('register/', CreateUserView.as_view(), name='register'),
    path('login/', CreateTokenView.as_view(), name='login'),
    path('account/', ManageAccountView.as_view(), name='account'),
    path('accounts/create/', AccountCreateView.as_view(), name='create-account'),
    path('accounts/all/', AccountListView.as_view(), name='all-accounts'),
    path('deposit/', DepositView.as_view(), name='deposit'),
    path('withdraw/', WithdrawView.as_view(), name='withdraw'),
    path('transfer/', TransferView.as_view(), name='transfer'),
    path('users/lookup/', UserLookupView.as_view(), name='user-lookup'),
]