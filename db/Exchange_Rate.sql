--create database Exchange_Rate;

use Exchange_Rate;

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

--INSERT INTO rates (base_currency, target_currency, rate, rate_date) VALUES
--('USD', 'EUR', 0.85 /* Update rate here */, '2025-09-20'),
--('USD', 'GBP', 0.76 /* Update rate here */, '2025-09-20'),
--('USD', 'JPY', 110.25 /* Update rate here */, '2025-09-20'),
--('USD', 'CAD', 1.32 /* Update rate here */, '2025-09-20'),
--('USD', 'AUD', 1.45 /* Update rate here */, '2025-09-20'),
--('USD', 'CHF', 0.92 /* Update rate here */, '2025-09-20'),
--('USD', 'INR', 82.50 /* Update rate here */, '2025-09-20'),
--('USD', 'CNY', 6.85 /* Update rate here */, '2025-09-20'),
--('USD', 'MXN', 19.75 /* Update rate here */, '2025-09-20'),
--('USD', 'SGD', 1.34 /* Update rate here */, '2025-09-20'),
--('USD', 'NZD', 1.55 /* Update rate here */, '2025-09-20'),
--('USD', 'KRW', 1200.00 /* Update rate here */, '2025-09-20'),
--('USD', 'BRL', 5.60 /* Update rate here */, '2025-09-20'),
--('USD', 'ZAR', 17.20 /* Update rate here */, '2025-09-20'),
--('USD', 'RUB', 75.00 /* Update rate here */, '2025-09-20'),
--('USD', 'TRY', 33.10 /* Update rate here */, '2025-09-20'),
--('USD', 'HKD', 7.80 /* Update rate here */, '2025-09-20'),
--('USD', 'NOK', 10.50 /* Update rate here */, '2025-09-20'),
--('USD', 'SEK', 10.20 /* Update rate here */, '2025-09-20'),
--('USD', 'DKK', 6.80 /* Update rate here */, '2025-09-20');

--drop table rates;
--delete from rates;

--alter table rates 
--add constraint DF_fetched_at default cast(getdate() as time) for fetched_at;

--- dont use this
--with LatestDate AS (
--    select top 1 rate_date
--    from rates
--    order by rate_date desc
--)
--        select base_currency,target_currency,rate,rate_date 
--        from rates 
--        where rate_date = (select rate_date from LatestDate)
--        group by base_currency,target_currency,rate,rate_date
--- dont use this

--- dont use this
--select base_currency,target_currency,max(rate) as rate,max(rate_date) as latest_date
--from rates
--group by base_currency,target_currency,rate;
--- dont use this

--- dont use this
--select r.base_currency,r.target_currency,r.rate, r.rate_date
--from rates r
--inner join(
--select base_currency,target_currency,MAX(rate_date) as latestdate
--from rates
--group by base_currency,target_currency
--) t 
--on r.base_currency = t.base_currency
--and r.target_currency = t.target_currency
--and r.rate_date = t.latestdate;

--select base_currency,target_currency,max(rate) as max_rate
--        from rates
--        where rate_date >= '2025-09-16' and rate_date <= '2025-09-22' 
--        group by base_currency,target_currency

--select * from rates;

--select r.base_currency,r.target_currency,max(r.rate) as max_rate,r.rate_date
--from rates r
--inner join(
--select base_currency, target_currency, rate_date
--from rates
--) t
--on r.base_currency = t.base_currency
--and r.target_currency = t.target_currency
--and r.rate_date = t.rate_date
--where r.rate_date >= '2025-09-1' and r.rate_date <= '2025-09-30' 
--group by r.base_currency,r.target_currency


--with max_rate_date as(                                                
--select rate_date
--from rates
--where rate = max(rate)
--group by base_currency,target_currency)
--select r.base_currency,r.target_currency,max(r.rate) as max_rate,m.rate_date
--from rates r
--inner join max_rate_date m
--on r.rate_date = m.rate_date
--where r.rate_date >= '2025-09-01' and r.rate_date <= '2025-09-30'
--group by r.base_currency,r.target_currency,r.rate_date
                          
--WITH max_rate_date AS (
--    SELECT base_currency, target_currency, MAX(rate) AS max_rate
--    FROM rates
--    WHERE rate_date >= '2025-09-01' AND rate_date <= '2025-09-30'
--    GROUP BY base_currency, target_currency
--)
--SELECT r.base_currency, r.target_currency, r.rate AS max_rate, r.rate_date
--FROM rates r
--INNER JOIN max_rate_date m
--    ON r.base_currency = m.base_currency
--    AND r.target_currency = m.target_currency
--    AND r.rate = m.max_rate
--WHERE r.rate_date >= '2025-09-01' AND r.rate_date <= '2025-09-30'
--ORDER BY r.base_currency, r.target_currency;
--- dont use this

WITH RankedRates AS (
    SELECT 
        base_currency,
        target_currency,
        rate,
        rate_date,
        ROW_NUMBER() OVER (
            PARTITION BY base_currency, target_currency 
            ORDER BY rate DESC, rate_date DESC
        ) AS rn
    FROM rates
)
SELECT 
    base_currency,
    target_currency,
    rate,
    rate_date
FROM RankedRates
WHERE rn = 1;
