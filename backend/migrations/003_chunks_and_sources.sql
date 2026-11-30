BEGIN;

CREATE TABLE public.chunks (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid() NOT NULL,
    paper_id uuid NOT NULL,
    chunk_index integer NOT NULL,
    section text,
    content text NOT NULL,
    token_count integer NOT NULL,
    created_at timestamptz DEFAULT now(),
    Foreign Key (paper_id) REFERENCES public.papers(id) ON DELETE CASCADE,
    Unique (paper_id, chunk_index)
);

CREATE TABLE public.message_sources (
    message_id uuid NOT NULL,
    chunk_id uuid NOT NULL,
    rank integer NOT NULL,
    score float NOT NULL,
    Foreign Key (message_id) REFERENCES public.messages(id) ON DELETE CASCADE,
    Foreign Key (chunk_id) REFERENCES public.chunks(id) ON DELETE CASCADE,
    Primary Key (message_id, chunk_id)
);

COMMIT;