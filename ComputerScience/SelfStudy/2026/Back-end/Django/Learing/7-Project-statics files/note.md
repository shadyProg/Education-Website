## confiure settings 

/project/settings

- Templates add this Value
'DIRS': [os.path.join(BASE_DIR,'templates')],

''' this by default and if you want attempt diffrence this locations '''


STATICFILES_DIR = [BASE_DIR / 'static']
MEDIA_ROOT = os.path.join(BASE_DIR,'media')
MEDIA_URL = 'media/'


in /project/urls.py
from django.conf import settings
from django.conf.urls.static import static

if settings.DEBUG:
    urlpatterns == static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


download this packge for support image
 pip install pillow
 


 المارة الجاية صلح ال top section 
 هو مفروض متشابه بس بغير كلمة او رابط مع كل صفحة 