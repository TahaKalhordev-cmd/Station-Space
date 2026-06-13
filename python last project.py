# project
import datetime as dt 
class Mission:
    def __init__(self,titel:str,num_process:int):
        self.titel=titel
        self.num_process=num_process
        self.vaziat=False
    def vaziat_task(self)->None:
        'If mission completed ,use from this method'
        self.vaziat=True
    def info(self)->str :
        'return information from Mission'
        print(f'''information:
            Titel : {self.titel}
            prefrence : {self.num_process}
            situation : {self.vaziat}
            Created at {dt.datetime.now()}''')
            
class Astronaut:
    def __init__(self,name:str,list_complete:list):
        self.name=name
        self.list_complete=set(list_complete)
        self.args_completed=set()
    def add_mission(self,*args:str)->list :
        'Add mission'
        for i in args:
   
            self.list_complete.add(i)
        return self.list_complete
    def complete_mission(self,*args_completed:str)->str:
        'defint mission completed'
        for j in args_completed :
            if j in self.list_complete:
                print(f'{j} : completed')
                self.args_completed.add(j)
            else:
                print(f'There is not this mission:{j}')
    def mission(self)->list :
        'return list of mission'
        return list(self.list_complete)
    def percent_progress(self)->str:
        'return percen progress from astronaut'
        total=len(self.list_complete)
        mild=len(self.args_completed)
        try :
            return f'{(mild/total)*100}%'
        except ZeroDivisionError :
            return 'no mission'
    
class SpaceStaion:
    def __init__(self,name_station:str,list_astronauts:list):
        self.name_station=name_station
        self.list_astronauts=list_astronauts
    def add_new_astronaut(self,*new:str)->None:
        'append new astronaut'
        for i in new:
            self.list_astronauts.append(i)
    def report(self,*Astronauts_m)->str:
        'show report of Space station'
        print('------------------------------------------------------')
        print('report :')
        test=0
        test1=0
        for model in Astronauts_m :
            number_mission=len(model.list_complete)
            number_mission_completed=len(model.args_completed)
            test1+=number_mission_completed
            test+=number_mission
        print(f'\t\tnumber mission : {test}')
        print(f'\t\tnumber mission completed : {test1}')
        for model in Astronauts_m :
            print(f'\t\t{model.name}:')
            print(f'\t\tMission progress : {model.percent_progress()}')
            print(f'\t\tMissions : {model.list_complete}')
        
        print('------------------------------------------------------')

a='Ali'
b='Cris'

d=SpaceStaion('name_station',[a,b])
first_m=Mission('first mission',4)
second_m=Mission('Second mission',2)
first_m.vaziat_task()
# print(first_m.info())
# print(second_m.info())
first=Astronaut(a, [])
print(first.percent_progress())
second=Astronaut(b,['third mission','forth mission','fifth mission'])
first.add_mission('fgrgt','wr','ii','first mission')
second.add_mission('gt')
first.complete_mission('first mission','wr')
second.complete_mission('third mission','f')
first_percent=first.percent_progress()
second_percent=second.percent_progress()
        
        
d.report(first,second)
        
        
        
        
        
        
        