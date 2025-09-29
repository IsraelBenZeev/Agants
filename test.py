# # from ast import If


# # print(1);
# # print("hello world")
# # print(1<2)
# # print(1>2)
# # print(True)
# # name = "israel"
# # age = 25
# # print(name +" age: "+str(age))
# # print(f"{name} {age}")
# # if age < 18:
# #     print("greate from 18")
# # else: print("less from 18")
# # for i in range(5,10):
# #     print(f"i: {i+1}")

# # colors = ["yellow", "red","green","blue"]
# # print("colors:", colors)
# # print(colors[0])
# # for i in range(len(colors)):
# #     print(colors[i])


# # person = {
# #     "name": "israel",
# #     "age": 25,
# #     "phon": "050333333",
# # }
# # print("person: ", person)
# # print(person["name"])
# # for i in person:
# #     print(person[i])

# # colors.append("r");
# # colors.append("r");
# # print(colors);
# # colors.remove("r");
# # print(colors);
# # names = {"israel","moshe"}
# # print(names);
# # names.add("yossef")
# # print(names);
# # names.add("yossef")
# # print(names);
# # class PersonClass:
# #     def __init__(self,name,age) -> None:
# #         self.name = name
# #         self.age = age
# #     def __repr__(self) -> str:
# #         return f"name: {name} age: {age}"
# #     def __str__(self) -> str:
# #         return f"name: {name} age: {age}"

# # p1 = PersonClass("moshe",23);
# # print("p1: ",p1)
# import asyncio
# async def do_task(num, delay):
#     await asyncio.sleep(delay);
#     print(num);
# async def main():
#     task1 = asyncio.create_task(do_task(1,3))
#     task2 = asyncio.create_task(do_task(2,2))
#     task3 = asyncio.create_task(do_task(3,1))
#     await asyncio.gather(task1,task2,task3)
#     # await do_task(1,4);
#     # await do_task(2,1);

# asyncio.run(main())
from google import genai

# הכנס כאן את מפתח ה-API שלך
client = genai.Client(api_key="GOOGLE_API_KEY")

try:
    response = client.models.generate_content(
        model="gemini-2.5-flash", contents="Hello! Test if my API key works."
    )
    print("API key עובד! התגובה מהמנוע:")
    print(response.text)
except Exception as e:
    print("שגיאה: ", e)
