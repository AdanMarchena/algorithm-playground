-- Database schema for algorithm-playground
--  Created by Adán Marchena on 2025-10-01

-- Tabla de usuarios
CREATE TABLE IF NOT EXISTS users (
  id SERIAL PRIMARY KEY,
  email VARCHAR(255) UNIQUE NOT NULL,
  username VARCHAR (100) UNIQUE NOT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Tabla de datasets
CREATE TABLE IF NOT EXISTS datasets (
  id SERIAL PRIMARY KEY,
  user_id INTEGER REFERENCES users(id),
  filename VARCHAR(255) NOT NULL,
  file_path VARCHAR(500),
  file_size INTEGER,
  row_count INTEGER,
  column_count INTEGER,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
);

-- Tabla de ejecuciones de algoritmos
CREATE TABLE IF NOT EXISTS algorithm_runs(
  id SERIAL PRIMARY KEY,
  dataset_id INTEGER REFERENCES datasets(id),
  algorithm_name VARCHAR (100) NOT NULL,
  parameters JSONB,
  status VARCHAR (50) DEFAULT 'running',
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  completed_at TIMESTAMP
);

-- Tabla de resultados
CREATE TABLE IF NOT EXISTS algorithm_results(
  id SERIAL PRIMARY KEY,
  run_id INTEGER REFERENCES algorithm_runs(id),
  result_type VARCHAR(100),
  result_data JSONB,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Índices para mejor performance
CREATE INDEX IF NOT EXISTS edx_algorithm_runs_dataset_id ON algorithm_runs(dataset_id);
CREATE INDEX IF NOT EXISTS idx_algoritmh_runs_status ON algorithm_runs(status);
CREATE INDEX IF NOT EXISTS idx_algorithm_results_run_id ON algorithm_results(run_id);
