CREATE TABLE IF NOT EXISTS public.sales (
    transaction_id VARCHAR(50) PRIMARY KEY,
    sale_date DATE NOT NULL,
    customer_id VARCHAR(50),
    product_id VARCHAR(50) NOT NULL,
    product_name VARCHAR(150) NOT NULL,
    category VARCHAR(100),
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    unit_price NUMERIC(12,2) NOT NULL CHECK (unit_price >= 0),
    discount NUMERIC(5,2) DEFAULT 0 CHECK (discount BETWEEN 0 AND 100),
    total_amount NUMERIC(14,2) NOT NULL CHECK (total_amount >= 0),
    region VARCHAR(100),
    payment_method VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_sales_sale_date
ON public.sales(sale_date);

CREATE INDEX IF NOT EXISTS idx_sales_category
ON public.sales(category);

CREATE INDEX IF NOT EXISTS idx_sales_product_id
ON public.sales(product_id);
