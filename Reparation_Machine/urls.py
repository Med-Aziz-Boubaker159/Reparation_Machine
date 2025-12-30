
from django.contrib import admin
from django.urls import path , include
from .views import * 
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
) 


urlpatterns = [

path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),#
path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
path('create_user/', CreateUserAPIView.as_view(), name='CreateUserAPIView'),
path('create_technician/', CreateTechnicianAPIView.as_view(), name='CreateUserAPIView'),#post
path('create_ticket/', CreateTicketView.as_view(), name='CreateTicketView'),
path('create_machine/',AddMachineView.as_view(), name='AddMachineView'),
path('create_machineFmily/',AddMachineFamilyView.as_view(), name='AddMachineFamilyView'),
path('take_tiket/',TakeTicketView.as_view(), name='TakeTicketView'),
path('tickets/delete/',DeleteTicketView.as_view(), name='delete-ticket'),
path('tickets/', TicketListAPIView.as_view(), name='ticket-list'),
path('machines/', MachineListAPIView.as_view(), name='machine-list'),
path('machine_familyList/', MachineFamilyListAPIView.as_view(), name='machineFamilyList'),
path('close_ticke/', CloseTicketView.as_view(), name='CloseTicke'),
path('filter_tickets_By_Status/', FilterTicketsByStatusView.as_view(), name='filter_tickets_By_Status'),
path('user_tickets/', UserTicketsView.as_view(), name='user_tickets'),
path('delet_user/', DeleteUserAPIView.as_view(), name='delet_user'),
path('delet_technician/', DeleteTechnicianAPIView.as_view(), name='delet_technician'),
path('list_users/', UserListAPIView.as_view(), name='list_users'),
path('list_tecnician/',  TecnicianListAPIView.as_view(), name='list_tecnician'),
path('role/',RoleView.as_view(), name='role'),


]
