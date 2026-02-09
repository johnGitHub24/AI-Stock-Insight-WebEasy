# Generated migration file
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Stock',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('code', models.CharField(max_length=10, unique=True, verbose_name='股票代碼')),
                ('name', models.CharField(max_length=100, verbose_name='股票名稱')),
                ('market', models.CharField(default='TW', max_length=20, verbose_name='市場')),
                ('created_at', models.DateTimeField(auto_now_add=True, verbose_name='建立時間')),
                ('updated_at', models.DateTimeField(auto_now=True, verbose_name='更新時間')),
            ],
            options={
                'verbose_name': '股票',
                'verbose_name_plural': '股票',
                'db_table': 'stocks',
                'ordering': ['code'],
            },
        ),
        migrations.CreateModel(
            name='StockPrice',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('date', models.DateField(verbose_name='日期')),
                ('open_price', models.DecimalField(decimal_places=2, max_digits=10, verbose_name='開盤價')),
                ('high_price', models.DecimalField(decimal_places=2, max_digits=10, verbose_name='最高價')),
                ('low_price', models.DecimalField(decimal_places=2, max_digits=10, verbose_name='最低價')),
                ('close_price', models.DecimalField(decimal_places=2, max_digits=10, verbose_name='收盤價')),
                ('volume', models.BigIntegerField(verbose_name='成交量')),
                ('created_at', models.DateTimeField(auto_now_add=True, verbose_name='建立時間')),
                ('stock', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='prices', to='stocks.stock', verbose_name='股票')),
            ],
            options={
                'verbose_name': '股價資料',
                'verbose_name_plural': '股價資料',
                'db_table': 'stock_prices',
                'ordering': ['-date'],
            },
        ),
        migrations.CreateModel(
            name='TechnicalIndicator',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('date', models.DateField(verbose_name='日期')),
                ('ma5', models.DecimalField(blank=True, decimal_places=2, max_digits=10, null=True, verbose_name='MA5')),
                ('ma20', models.DecimalField(blank=True, decimal_places=2, max_digits=10, null=True, verbose_name='MA20')),
                ('rsi', models.DecimalField(blank=True, decimal_places=2, max_digits=5, null=True, verbose_name='RSI')),
                ('macd', models.DecimalField(blank=True, decimal_places=2, max_digits=10, null=True, verbose_name='MACD')),
                ('created_at', models.DateTimeField(auto_now_add=True, verbose_name='建立時間')),
                ('stock', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='indicators', to='stocks.stock', verbose_name='股票')),
            ],
            options={
                'verbose_name': '技術指標',
                'verbose_name_plural': '技術指標',
                'db_table': 'technical_indicators',
                'ordering': ['-date'],
            },
        ),
        migrations.CreateModel(
            name='Prediction',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('date', models.DateField(verbose_name='預測日期')),
                ('model_type', models.CharField(choices=[('rf', 'Random Forest'), ('xgb', 'XGBoost'), ('lstm', 'LSTM')], max_length=10, verbose_name='模型類型')),
                ('prediction', models.DecimalField(decimal_places=2, max_digits=10, verbose_name='預測價格')),
                ('confidence', models.DecimalField(blank=True, decimal_places=2, max_digits=5, null=True, verbose_name='信心度')),
                ('actual_price', models.DecimalField(blank=True, decimal_places=2, max_digits=10, null=True, verbose_name='實際價格')),
                ('created_at', models.DateTimeField(auto_now_add=True, verbose_name='建立時間')),
                ('stock', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='predictions', to='stocks.stock', verbose_name='股票')),
            ],
            options={
                'verbose_name': '預測結果',
                'verbose_name_plural': '預測結果',
                'db_table': 'predictions',
                'ordering': ['-date', '-created_at'],
            },
        ),
        migrations.AddIndex(
            model_name='stockprice',
            index=models.Index(fields=['stock', '-date'], name='stock_price_stock_i_idx'),
        ),
        migrations.AddIndex(
            model_name='prediction',
            index=models.Index(fields=['stock', '-date'], name='predictions_stock_i_idx'),
        ),
        migrations.AlterUniqueTogether(
            name='stockprice',
            unique_together={('stock', 'date')},
        ),
        migrations.AlterUniqueTogether(
            name='technicalindicator',
            unique_together={('stock', 'date')},
        ),
    ]





















