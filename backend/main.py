from fastapi import FastAPI, HTTPException, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import pandas as pd
import numpy as np
import json
from datetime import datetime
import io

# Importamos nuestros módulos
from database import get_db_connection, test_connection
from models import (
  Dataset, AlgorithmRun, AlgorithmResult, AlgorithmResponse, 
  PCAParameters, KMeansParameters, KMedoidsParameters, RandomForestParameters
)

# Importamos algoritmos de scikit-learn
from sklearn.decomposition import PCA


