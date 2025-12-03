from dotenv import load_dotenv
load_dotenv()

from src.getAudio import getSoundfromUser
from src.graph import create_checkpointer
from langgraph.checkpoint.mongodb import MongoDBSaver  






"""create checkpointer instance"""


MONGODB_URI = "mongodb://root:example@localhost:27017/"
config={"configurable": {"thread_id":"1"}}
def init():
    with MongoDBSaver.from_conn_string(MONGODB_URI,db_name="langgraph_db") as checkpointer:    
        graph=create_checkpointer(checkpointer)
        uservoice=getSoundfromUser()
        print("You Said: ", uservoice)
        for event in graph.stream({"messages":[{"role":"user","content":uservoice}]},config=config,stream_mode="values"):
            if "messages" in event:
                event["messages"][-1].pretty_print()
init()                


# message -> chatnode -> call available tools -> get response -> pass to next node or repeat toll
