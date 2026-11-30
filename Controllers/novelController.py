import sys
sys.path.insert(0, "../Models")
sys.path.insert(0, "../Views")

from controller import DataController 
from views import novels 
#from novel import Novel

class NovelController(DataController):
    def getNovels():
        return
        #novels = []
        
        #for i in range(0,10):
            #novels.append(novel(f"Title: {i}"))
        
        #return novels
        
    def getView(parent, sceneController):
        return novels(parent, sceneController)