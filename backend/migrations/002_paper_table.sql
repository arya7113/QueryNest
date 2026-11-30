BEGIN;
Drop Table public.documents;

Create Table public.papers(
    id uuid PRIMARY KEY DEFAULT gen_random_uuid() NOT NULL,
    arxiv_id text Unique NOT NULL,
    title text NOT NULL,
    authors text [] NOT NULL,
    abstract text NOT NULL,
    categories text [] NOT NULL,
    published_at timestamptz NOT NULL,
    url text NOT NULL,
    source_type text check (source_type in ('pdf', 'html')),
    status text NOT NULL DEFAULT 'pending' check (status in ('pending', 'processed', 'failed')),
    created_at timestamptz DEFAULT now()
);

Create Index idx_papers_published_at ON public.papers USING btree (published_at);

COMMIT;