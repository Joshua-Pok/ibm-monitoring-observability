<!--markdownlint-disable-->


## Step Goal
Create a stateless, formatting function that accepts the necessary pieces of a metric(name, description, type value and labels) and returns the strictly formmatted multi line string showin in the background knowledge


## Step Goal 

create a Registry Class that can store metric data, update a metric's value and return a collection of all stored metrics


class Registry():

def __init__(self):
self.metrics = {} 


def update(self, metric, value):
if not self.metrics[metric]:
self.metrics[value] = 0
self.metrics[metric] += value


def Snapshot(self):
return self.metrics
