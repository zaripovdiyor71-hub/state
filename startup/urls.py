
from django.contrib import admin
from django.urls import path
from blog.views import *


urlpatterns = [
    path('admin/', admin.site.urls),
    path("",HomePage,),
    # path("aloqa/",AloqatPage)
    path("kirish/kir/",kirishPage),
    path("royhat/",RoyhatPage),
]
urlpatterns += static(setting.MEDIA_URL,document_root=setting.MEDIA_ROO )


# axmedov54