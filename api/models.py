from django.db import models


class CalculatorEntry(models.Model):
    first_value = models.FloatField(verbose_name='Первое значение')
    second_value = models.FloatField(verbose_name='Второе значение')
    operator = models.CharField(max_length=1, verbose_name='Оператор')
    result = models.FloatField(verbose_name='Результат')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')

    class Meta:
        verbose_name = 'Запись калькулятора'
        verbose_name_plural = 'Записи калькулятора'

    def __str__(self):
        return f'{self.first_value} {self.operator} {self.second_value} = {self.result}'


class TemperatureEntry(models.Model):
    temperature = models.FloatField(verbose_name='Температура')
    category = models.CharField(max_length=20, verbose_name='Категория')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')

    class Meta:
        verbose_name = 'Запись температуры'
        verbose_name_plural = 'Записи температуры'

    def __str__(self):
        return f'{self.temperature}°C — {self.category}'
