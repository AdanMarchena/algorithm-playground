from pydantic import BaseModel
from typing import Optional, Dict, Any, List
from datetime import datetime

# Modelo para subir datasets
class DatasetCreate(BaseModel):
  filename: str
  file_size: int
  row_count: int
  column_count: int

class Dataset(BaseModel):
  id: int
  created_at: datetime

  class Config:
    from_attribute = True # Para compatibilidad con ORM

# Modelo para ejecutar algoritmos
class AlgorithmRunCreate(BaseModel):
  dataset_id: int
  algorithm_name: str # 'pca', 'kmeans', 'kmedoids', 'randomforest', 'análisis de arquetipos'
  parameters: Dict[str, Any]

class AlgorithmRun(AlgorithmRunCreate):
  id: int
  status: str # 'running', 'completed', 'failed'
  created_at: datetime
  completed_at: Optional[datetime] = None

  class Config:
    from_attribute = True
  
# Modelo para resultados de algoritmos
class AlgorithmResultCreate(BaseModel):
  run_id: int
  algorithm_name: str
  status: str
  results: Dict[str, Any] # Métricas, visualizaciones, explicaciones
  explanation: str

# Modelos específicos para cada algoritmo
class PCAParameters(BaseModel):
  n_components: int = 2
  scale_data: bool = True

class KMeansParameters(BaseModel):
  n_clusters: int = 3
  metric: str = 'euclidean'
  max_iter: int = 300

class KMedoidsParameters(BaseModel):
  n_clusters: int = 3
  metric: str = 'euclidean'
  max_iter: int = 300

class RandomForestParameters(BaseModel):
  n_estimators: int = 10
  max_depth: Optional[int] = None
  random_state: int = 42
  