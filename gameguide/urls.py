from django.urls import path
from . import views
 
app_name = 'gameguide'
 
urlpatterns = [
    # photoアプリへのアクセスはviewsモジュールのIndexViewを実行
    path('', views.IndexView.as_view(), name='index'),
    path('post/', views.CreatePhotoView.as_view(), name='post'),
    path('post_done/',views.PostSuccessView.as_view(),name='post_done'),
   
    path('user-list/<int:user>',
         views.UserView.as_view(),
         name='user_list'),
     
     path("gameguide_detail/<int:pk>/", views.gameguide_detail, name="gameguide_detail"), 
    #path('gameguide_detail/<int:pk>',
         #views.DetailView.as_view(),
         #name = 'gameguide_detail'
         #),


     path('gameguide/<int:pk>/delete/',
          views.GameguideDeleteView.as_view(),
          name = 'gameguide_delete'
          ),
     
     path('mypage/',
          views.MypageView.as_view(),
          name= 'mypage'
          ),
]