from enum import Enum

class States_enum(str,Enum): 
    training = "training"
    validated = "validated"
    deployed = "deployed"
    undeployed = "undeployed"
    
    