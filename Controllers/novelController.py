from controller import DataController 
from views import Novels 
from novel import Novel

class NovelController(DataController):
    def getNovels():
        novels = []
        
        for i in range(0,10):
            novels.append(Novel(f"Title: {i}"))
        
        return novels
        
    def getView(self, parent, sceneController):
        novels = self.getNovels()
        return Novels(parent, sceneController, novels)