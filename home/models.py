from django.db import models


class HeroSection(models.Model):
    badge_ru = models.CharField(max_length=255, default='Приём на 2025/2026 год открыт')
    badge_kg = models.CharField(max_length=255, default='2025/2026-окуу жылына кабыл алуу ачык')

    title_top_ru = models.CharField(max_length=255, default='Качественное образование')
    title_top_kg = models.CharField(max_length=255, default='Сапаттуу билим')

    title_bottom_ru = models.CharField(max_length=255, default='для каждого ребёнка')
    title_bottom_kg = models.CharField(max_length=255, default='ар бир бала үчүн')

    desc_ru = models.TextField(default='Школа №1 — современное учебное заведение с профессиональными педагогами, инновационными методиками и уютной атмосферой для полноценного развития.')
    desc_kg = models.TextField(default='№1 мектеп — кесипкөй мугалимдери, заманбап окутуу усулдары жана ар тараптуу өнүгүүгө ыңгайлуу чөйрөсү бар заманбап билим берүү мекемеси.')

    button_apply_ru = models.CharField(max_length=100, default='Оставить заявку')
    button_apply_kg = models.CharField(max_length=100, default='Билдирме калтыруу')

    button_programs_ru = models.CharField(max_length=100, default='Программы')
    button_programs_kg = models.CharField(max_length=100, default='Программалар')

    students_count = models.CharField(max_length=20, default='850+')
    students_label_ru = models.CharField(max_length=100, default='Учеников')
    students_label_kg = models.CharField(max_length=100, default='Окуучу')

    teachers_count = models.CharField(max_length=20, default='45+')
    teachers_label_ru = models.CharField(max_length=100, default='Педагогов')
    teachers_label_kg = models.CharField(max_length=100, default='Мугалим')

    experience_count = models.CharField(max_length=20, default='30+')
    experience_label_ru = models.CharField(max_length=100, default='Лет опыта')
    experience_label_kg = models.CharField(max_length=100, default='Жылдык тажрыйба')

    university_count = models.CharField(max_length=20, default='95%')
    university_label_ru = models.CharField(max_length=100, default='Поступают в ВУЗы')
    university_label_kg = models.CharField(max_length=100, default='ЖОЖдорго өтөт')

    info_title_ru = models.CharField(max_length=255, default='Информация о школе')
    info_title_kg = models.CharField(max_length=255, default='Мектеп тууралуу маалымат')

    type_label_ru = models.CharField(max_length=100, default='Тип учреждения')
    type_label_kg = models.CharField(max_length=100, default='Мекеменин түрү')
    type_value_ru = models.CharField(max_length=255, default='Государственная общеобразовательная школа')
    type_value_kg = models.CharField(max_length=255, default='Мамлекеттик жалпы билим берүүчү мектеп')

    class_label_ru = models.CharField(max_length=100, default='Классы')
    class_label_kg = models.CharField(max_length=100, default='Класстар')
    class_value_ru = models.CharField(max_length=100, default='1 — 11 классы')
    class_value_kg = models.CharField(max_length=100, default='1 — 11-класстар')

    lang_label_ru = models.CharField(max_length=100, default='Языки обучения')
    lang_label_kg = models.CharField(max_length=100, default='Окутуу тилдери')
    lang_value_ru = models.CharField(max_length=100, default='Кыргызский, Русский')
    lang_value_kg = models.CharField(max_length=100, default='Кыргызча, Орусча')

    license_label_ru = models.CharField(max_length=100, default='Лицензия')
    license_label_kg = models.CharField(max_length=100, default='Лицензия')
    license_value = models.CharField(max_length=255, default='МОиН КР № 0012345, до 2028 г.')

    address_label_ru = models.CharField(max_length=100, default='Адрес')
    address_label_kg = models.CharField(max_length=100, default='Дарек')
    address_value = models.CharField(max_length=255, default='г. Манас, ул. Бабкина, 1')

    def __str__(self):
        return self.title_top_ru