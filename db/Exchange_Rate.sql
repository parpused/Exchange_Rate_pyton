--create database Exchange_Rate;

-- use Exchange_Rate;

--create table rates(
--id int primary key identity (1,1),
--base_currency char(3) not null,
--target_currency char(3) not null,
--rate decimal(18,2) not null,
--rate_date date not null,
--fetched_at time not null,
--constraint CHK_base_target check (base_currency <> target_currency),
--constraint UQ_rate_per_day unique (base_currency,target_currency,rate_date)
--)

--INSERT INTO rates (base_currency, target_currency, rate, rate_date) VALUES
--('USD', 'EUR', 0.85, '2025-09-16'),
--('USD', 'GBP', 0.76, '2025-09-16'),
--('USD', 'JPY', 110.25, '2025-09-16'),
--('USD', 'CAD', 1.32, '2025-09-16'),
--('USD', 'AUD', 1.45, '2025-09-16'),
--('USD', 'CHF', 0.92, '2025-09-16'),
--('USD', 'INR', 82.50, '2025-09-16'),
--('USD', 'CNY', 6.85, '2025-09-16'),
--('USD', 'MXN', 19.75, '2025-09-16'),
--('USD', 'SGD', 1.34, '2025-09-16'),
--('USD', 'NZD', 1.55, '2025-09-16'),
--('USD', 'KRW', 1200.00, '2025-09-16'),
--('USD', 'BRL', 5.60, '2025-09-16'),
--('USD', 'ZAR', 17.20, '2025-09-16'),
--('USD', 'RUB', 75.00, '2025-09-16'),
--('USD', 'TRY', 33.10, '2025-09-16'),
--('USD', 'HKD', 7.80, '2025-09-16'),
--('USD', 'NOK', 10.50, '2025-09-16'),
--('USD', 'SEK', 10.20, '2025-09-16'),
--('USD', 'DKK', 6.80, '2025-09-16');

--drop table rates;
--delete from rates;

--alter table rates 
--add constraint DF_fetched_at default cast(getdate() as time) for fetched_at;
-- select * from rates;

