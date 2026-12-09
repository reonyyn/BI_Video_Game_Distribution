--
-- PostgreSQL database dump
--

\restrict OtmveyJSISfRWzXkOTfJHDyBMwKlAliBosClMuTRyF6mQF3F8zcjBvlUR8y015W

-- Dumped from database version 19.0
-- Dumped by pg_dump version 19.0

-- Started on 2026-12-10 03:02:39

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- TOC entry 230 (class 1259 OID 16410)
-- Name: staging_steam_raw; Type: TABLE; Schema: staging; Owner: postgres
--

CREATE TABLE staging.staging_steam_raw (
    steam_app_id bigint NOT NULL,
    game_name text,
    release_date text,
    developer text,
    response_data jsonb,
    extracted_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP
);


ALTER TABLE staging.staging_steam_raw OWNER TO postgres;

--
-- TOC entry 5108 (class 0 OID 16410)
-- Dependencies: 230
-- Data for Name: staging_steam_raw; Type: TABLE DATA; Schema: staging; Owner: postgres
--

COPY staging.staging_steam_raw (steam_app_id, game_name, release_date, developer, response_data, extracted_at) FROM stdin;
\.


--
-- TOC entry 4954 (class 2606 OID 16418)
-- Name: staging_steam_raw staging_steam_raw_pkey; Type: CONSTRAINT; Schema: staging; Owner: postgres
--

ALTER TABLE ONLY staging.staging_steam_raw
    ADD CONSTRAINT staging_steam_raw_pkey PRIMARY KEY (steam_app_id);


-- Completed on 2026-12-10 03:02:39

--
-- PostgreSQL database dump complete
--

\unrestrict OtmveyJSISfRWzXkOTfJHDyBMwKlAliBosClMuTRyF6mQF3F8zcjBvlUR8y015W

