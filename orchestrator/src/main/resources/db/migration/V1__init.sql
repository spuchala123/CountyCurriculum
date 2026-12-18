CREATE TABLE family (
  id          uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  name        text NOT NULL,
  created_at  timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE chat_session (
  id          uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  family_id   uuid NOT NULL REFERENCES family(id),
  grade       smallint,
  subject     text,
  title       text,
  created_at  timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE chat_message (
  id          uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  session_id  uuid NOT NULL REFERENCES chat_session(id) ON DELETE CASCADE,
  role        text NOT NULL CHECK (role IN ('user', 'assistant')),
  content     text NOT NULL,
  sources     jsonb,
  created_at  timestamptz NOT NULL DEFAULT now()
);

CREATE INDEX idx_chat_session_family ON chat_session(family_id, created_at DESC);
CREATE INDEX idx_chat_message_session ON chat_message(session_id, created_at);
