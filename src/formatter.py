import enum


class MetricType(enum.Enum):
    COUNTER = "counter"
    GAUGE = "gauge"
    HISTOGRAM = "historgram"


def createMetric(name: str, description: str, metric_type: MetricType, value: int, labels: dict):


    labelString = ",".join(f'{key}="{value}"' for key, value in labels.items()) if labels else ""


    res = f"""
    # HELP {name} {description}
    # TYPE {name} {metric_type}
    # {name}{labelString} {value}
    """

    print(res)
    return res




