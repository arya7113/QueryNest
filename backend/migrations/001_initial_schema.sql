--
-- PostgreSQL database dump
--
-- Dumped from database version 15.17 (Debian 15.17-1.pgdg13+1)
-- Dumped by pg_dump version 15.17 (Debian 15.17-1.pgdg13+1)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Name: pgcrypto; Type: EXTENSION; Schema: -; Owner: -
--

CREATE EXTENSION IF NOT EXISTS pgcrypto WITH SCHEMA public;


--
-- Name: EXTENSION pgcrypto; Type: COMMENT; Schema: -; Owner: -
--

COMMENT ON EXTENSION pgcrypto IS 'cryptographic functions';


SET default_tablespace = '';

SET default_table_access_method = heap;



CREATE TABLE public.users (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid() NOT NULL,
    email text UNIQUE NOT NULL,
    name text,
    created_at timestamp without time zone DEFAULT now(),
    avatar_url text,
    provider text,
    provider_id text
);

CREATE TABLE public.chats (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid() NOT NULL,
    user_id uuid NOT NULL,
    title text,
    created_at timestamp without time zone DEFAULT now(),
    FOREIGN Key (user_id) REFERENCES public.users(id) ON DELETE CASCADE
);

CREATE TABLE public.documents (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid() NOT NULL,
    chat_id uuid NOT NULL,
    filename text NOT NULL,
    file_type text,
    file_size integer,
    storage_path text NOT NULL,
    uploaded_at timestamp without time zone DEFAULT now(),
    FOREIGN Key (chat_id) REFERENCES public.chats(id) ON DELETE CASCADE
);

CREATE TABLE public.messages (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid() NOT NULL,
    chat_id uuid NOT NULL,
    role text,
    content text NOT NULL,
    created_at timestamp without time zone DEFAULT now(),
    CONSTRAINT messages_role_check CHECK ((role = ANY (ARRAY['user'::text, 'assistant'::text]))),
    Foreign Key (chat_id) REFERENCES public.chats(id) ON DELETE CASCADE
);


CREATE TABLE public.chat_summaries (
    chat_id uuid PRIMARY KEY NOT NULL, 
    summary text NOT NULL,
    last_message_id uuid,
    updated_at timestamp without time zone DEFAULT now(),
    Foreign Key (chat_id) REFERENCES public.chats(id) ON DELETE CASCADE,
    Foreign Key (last_message_id) REFERENCES public.messages(id) ON DELETE SET NULL
);



--
-- Name: idx_chats_user_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX idx_chats_user_id ON public.chats USING btree (user_id);


--
-- Name: idx_documents_chat_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX idx_documents_chat_id ON public.documents USING btree (chat_id);


--
-- Name: idx_messages_chat_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX idx_messages_chat_id ON public.messages USING btree (chat_id);


