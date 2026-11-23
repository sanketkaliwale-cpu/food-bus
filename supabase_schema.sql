-- FOOD BUS database schema (Supabase Postgres)
-- Run this in Supabase Dashboard -> SQL Editor.
-- IMPORTANT: This app will access the database from the Streamlit server only.
-- Never put the Supabase service-role key in GitHub or expose it in browser/client code.

create extension if not exists pgcrypto;

create table if not exists public.users (
    id uuid primary key default gen_random_uuid(),
    email text not null unique,
    full_name text not null,
    phone text,
    password_hash text not null,
    role text not null default 'customer'
        check (role in ('customer', 'admin', 'delivery')),
    is_active boolean not null default true,
    created_at timestamptz not null default now(),
    updated_at timestamptz not null default now()
);

create table if not exists public.orders (
    id uuid primary key default gen_random_uuid(),
    customer_id uuid not null references public.users(id),
    customer_name text not null,
    phone text not null,
    address text not null,
    items jsonb not null default '{}'::jsonb,
    total numeric(10,2) not null check (total >= 0),
    status text not null default 'placed'
        check (status in ('placed', 'accepted', 'preparing', 'assigned', 'picked_up', 'delivered', 'cancelled')),
    assigned_delivery_id uuid references public.users(id),
    created_at timestamptz not null default now(),
    updated_at timestamptz not null default now()
);

create table if not exists public.memberships (
    id uuid primary key default gen_random_uuid(),
    customer_id uuid not null references public.users(id),
    plan_name text not null,
    price numeric(10,2) not null check (price >= 0),
    member_name text not null,
    phone text not null,
    status text not null default 'active'
        check (status in ('active', 'paused', 'cancelled', 'expired')),
    created_at timestamptz not null default now()
);

create index if not exists idx_users_email on public.users (lower(email));
create index if not exists idx_orders_customer_created on public.orders (customer_id, created_at desc);
create index if not exists idx_orders_delivery_status on public.orders (assigned_delivery_id, status);
create index if not exists idx_memberships_customer on public.memberships (customer_id, created_at desc);

-- Enable Row Level Security. The Streamlit server will use a server-side
-- service-role secret; do not expose that key to users or commit it to GitHub.
alter table public.users enable row level security;
alter table public.orders enable row level security;
alter table public.memberships enable row level security;

-- No public/anonymous policies are created intentionally.
-- Do not add broad public SELECT/INSERT/UPDATE policies.
