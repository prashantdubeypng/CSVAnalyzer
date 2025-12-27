import pandas as pd
class LoadData:
    def __init__(self,path):
        self.datapath = path
    def savedata(self):
        self.data = pd.read_csv(self.datapath)
        return self.data