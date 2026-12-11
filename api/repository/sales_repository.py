
async def fetch_sales(pool, region=None, category=None, limit=100, offset=0):
    conditions = []
    values = []

    if region:
        values.append(region)
        conditions.append(f"region = ${len(values)}")

    if category:
        values.append(category)
        conditions.append(f"category = ${len(values)}")

    where_clause = ""

    if conditions:
        where_clause = "WHERE " + " AND ".join(conditions)

    values.extend([limit, offset])

    query = f"""
        SELECT *
        FROM public.sales
        {where_clause}
        ORDER BY sale_date DESC
        LIMIT ${len(values) - 1}
        OFFSET ${len(values)}
    """

    async with pool.acquire() as connection:
        rows = await connection.fetch(query, *values)

    return [dict(row) for row in rows]


async def fetch_sale_by_id(pool, transaction_id):
    query = """
        SELECT *
        FROM public.sales
        WHERE transaction_id = $1
    """

    async with pool.acquire() as connection:
        row = await connection.fetchrow(query, transaction_id)

    return dict(row) if row else None


async def fetch_summary(pool):
    query = """
        SELECT
            COUNT(DISTINCT transaction_id) AS total_transactions,
            COALESCE(SUM(quantity), 0) AS total_quantity,
            COALESCE(SUM(total_amount), 0) AS total_revenue,
            COALESCE(AVG(total_amount), 0) AS average_order_value
        FROM public.sales
    """

    async with pool.acquire() as connection:
        row = await connection.fetchrow(query)

    return dict(row)


async def fetch_category_sales(pool):
    query = """
        SELECT
            category,
            COUNT(*) AS total_transactions,
            SUM(quantity) AS total_quantity,
            SUM(total_amount) AS total_revenue
        FROM public.sales
        GROUP BY category
        ORDER BY total_revenue DESC
    """

    async with pool.acquire() as connection:
        rows = await connection.fetch(query)

    return [dict(row) for row in rows]


async def fetch_region_sales(pool):
    query = """
        SELECT
            region,
            COUNT(*) AS total_transactions,
            SUM(quantity) AS total_quantity,
            SUM(total_amount) AS total_revenue
        FROM public.sales
        GROUP BY region
        ORDER BY total_revenue DESC
    """

    async with pool.acquire() as connection:
        rows = await connection.fetch(query)

    return [dict(row) for row in rows]


async def fetch_monthly_sales(pool):
    query = """
        SELECT
            TO_CHAR(DATE_TRUNC('month', sale_date), 'YYYY-MM')
                AS sale_month,
            COUNT(*) AS total_transactions,
            SUM(total_amount) AS total_revenue
        FROM public.sales
        GROUP BY DATE_TRUNC('month', sale_date)
        ORDER BY DATE_TRUNC('month', sale_date)
    """

    async with pool.acquire() as connection:
        rows = await connection.fetch(query)

    return [dict(row) for row in rows]
