# <<<<<<< HEAD
# =======
# # from django.apps import AppConfig


# # class HomeAppConfig(AppConfig):
# #     name = 'home_app'
# >>>>>>> 0b8e68709c04c25a875a1c91b36f54e029a9bd3a
# from django.apps import AppConfig


# class HomeAppConfig(AppConfig):
# <<<<<<< HEAD
#     name = 'home_app'
# =======
#     default_auto_field = "django.db.models.BigAutoField"
#     name = "home_app"
# >>>>>>> 0b8e68709c04c25a875a1c91b36f54e029a9bd3a

from django.apps import AppConfig


class HomeAppConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'home_app'
