from pydantic import BaseModel
from typing import List, Optional


class Column(BaseModel):
    name: str
    type: str
    constraints: Optional[str] = None


class Table(BaseModel):
    table_name: str
    columns: List[Column]
    indexes: List[str]
    relationships: List[str]


class Layer(BaseModel):
    layer_name: str
    components: List[str]


class ScaleEstimation(BaseModel):
    daily_active_users: int
    estimated_qps: int
    peak_qps: int
    storage_per_day_gb: float
    read_write_ratio: str


class SystemDesign(BaseModel):
    assumptions: List[str]
    overview: str
    scale_estimation: ScaleEstimation
    bottlenecks: List[str]

    functional_requirements: List[str]
    non_functional_requirements: List[str]

    architecture_layers: List[Layer]

    networking_design: List[str]
    security_layers: List[str]
    data_flow: List[str]

    database_design: List[Table]
    consistency_model: str
    replication_strategy: str
    sharding_strategy: str

    caching_strategy: List[str]
    async_processing: List[str]

    scaling_strategy: List[str]
    disaster_recovery: List[str]
    observability_stack: List[str]

    cost_considerations: List[str]
    tradeoffs: List[str]