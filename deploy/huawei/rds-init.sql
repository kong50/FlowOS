-- FlowOS 云上数据库初始化（RDS for MySQL 8.0）
-- 用法：mysql -h <rds-host> -u root -p < rds-init.sql
-- 说明：本地桌面版使用 SQLite，表结构一致；此处为云上多实例共享的等价结构。

CREATE DATABASE IF NOT EXISTS flowos
  DEFAULT CHARACTER SET utf8mb4
  DEFAULT COLLATE utf8mb4_0900_ai_ci;

CREATE USER IF NOT EXISTS 'flowos'@'%' IDENTIFIED BY 'CHANGE_ME_STRONG_PASSWORD';
GRANT SELECT, INSERT, UPDATE, DELETE ON flowos.* TO 'flowos'@'%';
FLUSH PRIVILEGES;

USE flowos;

-- 技能
CREATE TABLE IF NOT EXISTS skills (
  id            CHAR(36)     NOT NULL PRIMARY KEY,
  name          VARCHAR(120) NOT NULL,
  description   TEXT         NULL,
  category      VARCHAR(60)  NULL,
  status        VARCHAR(20)  NOT NULL DEFAULT 'draft',
  version       VARCHAR(20)  NOT NULL DEFAULT '1.0.0',
  workflow      JSON         NOT NULL,
  run_count     INT          NOT NULL DEFAULT 0,
  created_at    DATETIME(3)  NOT NULL DEFAULT CURRENT_TIMESTAMP(3),
  updated_at    DATETIME(3)  NOT NULL DEFAULT CURRENT_TIMESTAMP(3) ON UPDATE CURRENT_TIMESTAMP(3),
  KEY idx_skills_category (category),
  KEY idx_skills_updated (updated_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 技能版本快照
CREATE TABLE IF NOT EXISTS skill_versions (
  id             CHAR(36)     NOT NULL PRIMARY KEY,
  skill_id       CHAR(36)     NOT NULL,
  version        VARCHAR(20)  NOT NULL,
  parent_version VARCHAR(20)  NULL,
  snapshot       JSON         NOT NULL,
  changes        JSON         NULL,
  author         VARCHAR(80)  NULL,
  created_at     DATETIME(3)  NOT NULL DEFAULT CURRENT_TIMESTAMP(3),
  KEY idx_versions_skill (skill_id, created_at),
  CONSTRAINT fk_versions_skill FOREIGN KEY (skill_id) REFERENCES skills (id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 运行
CREATE TABLE IF NOT EXISTS runs (
  id           CHAR(36)     NOT NULL PRIMARY KEY,
  skill_id     CHAR(36)     NOT NULL,
  skill_name   VARCHAR(120) NULL,
  status       VARCHAR(24)  NOT NULL DEFAULT 'queued',
  progress     INT          NOT NULL DEFAULT 0,
  input        MEDIUMTEXT   NULL,
  result       MEDIUMTEXT   NULL,
  workflow     JSON         NULL,
  started_at   DATETIME(3)  NOT NULL DEFAULT CURRENT_TIMESTAMP(3),
  finished_at  DATETIME(3)  NULL,
  KEY idx_runs_skill (skill_id, started_at),
  KEY idx_runs_status (status),
  CONSTRAINT fk_runs_skill FOREIGN KEY (skill_id) REFERENCES skills (id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 节点级日志
CREATE TABLE IF NOT EXISTS run_logs (
  id         BIGINT       NOT NULL AUTO_INCREMENT PRIMARY KEY,
  run_id     CHAR(36)     NOT NULL,
  node_id    VARCHAR(64)  NULL,
  node_label VARCHAR(120) NULL,
  status     VARCHAR(24)  NOT NULL,
  message    TEXT         NULL,
  output     MEDIUMTEXT   NULL,
  duration_ms INT         NULL,
  created_at DATETIME(3)  NOT NULL DEFAULT CURRENT_TIMESTAMP(3),
  KEY idx_logs_run (run_id, id),
  CONSTRAINT fk_logs_run FOREIGN KEY (run_id) REFERENCES runs (id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 成果物
CREATE TABLE IF NOT EXISTS artifacts (
  id         CHAR(36)     NOT NULL PRIMARY KEY,
  run_id     CHAR(36)     NULL,
  skill_id   CHAR(36)     NULL,
  title      VARCHAR(200) NOT NULL,
  kind       VARCHAR(20)  NOT NULL DEFAULT 'markdown',
  content    MEDIUMTEXT   NULL,
  created_at DATETIME(3)  NOT NULL DEFAULT CURRENT_TIMESTAMP(3),
  KEY idx_artifacts_created (created_at),
  CONSTRAINT fk_artifacts_run FOREIGN KEY (run_id) REFERENCES runs (id) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 反馈与优化建议
CREATE TABLE IF NOT EXISTS feedback (
  id         CHAR(36)     NOT NULL PRIMARY KEY,
  run_id     CHAR(36)     NULL,
  skill_id   CHAR(36)     NULL,
  rating     VARCHAR(16)  NOT NULL,
  comment    TEXT         NULL,
  created_at DATETIME(3)  NOT NULL DEFAULT CURRENT_TIMESTAMP(3),
  KEY idx_feedback_skill (skill_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 用户偏好
CREATE TABLE IF NOT EXISTS profile (
  k          VARCHAR(80)  NOT NULL PRIMARY KEY,
  v          TEXT         NULL,
  updated_at DATETIME(3)  NOT NULL DEFAULT CURRENT_TIMESTAMP(3) ON UPDATE CURRENT_TIMESTAMP(3)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 设置（模型端点等；密钥字段单独加密后存放）
CREATE TABLE IF NOT EXISTS settings (
  k          VARCHAR(80)  NOT NULL PRIMARY KEY,
  v          TEXT         NULL,
  encrypted  TINYINT(1)   NOT NULL DEFAULT 0,
  updated_at DATETIME(3)  NOT NULL DEFAULT CURRENT_TIMESTAMP(3) ON UPDATE CURRENT_TIMESTAMP(3)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
