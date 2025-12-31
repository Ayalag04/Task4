from minio import Minio
import os
import random
import string

client = Minio(
    "localhost:9000",
    access_key="minioadmin",
    secret_key="minioadmin",
    secure=False
)

bucket_name = "my-bucket"

if not client.bucket_exists(bucket_name):
    client.make_bucket(bucket_name)

#Randomly create a new object 
def random_string(length=10):
    return ''.join(random.choices(string.ascii_lowercase, k=length))

object_name = random_string() + ".txt"
data = random_string(50).encode()

file_path = "temp.txt"
with open(file_path, "wb") as f:
    f.write(data)

client.fput_object(bucket_name, object_name, file_path)

print(f"Created object: {object_name}")


#List the existing objects.
print("Objects in bucket:")
for obj in client.list_objects(bucket_name):
    print(obj.object_name)



#Read the data of an existing object.
response = client.get_object(bucket_name, object_name)
content = response.read().decode()
print("Object data:", content)
response.close()
response.release_conn()



#Remove an existing object.
client.remove_object(bucket_name, object_name)
print("Object deleted")



#Update an existing object
new_data = b"updated data"
with open(file_path, "wb") as f:
    f.write(new_data)

client.fput_object(bucket_name, object_name, file_path)
print("Object updated")

#Versioning keeps different versions of the same object. 
# When you update an object, without versioning the old version is lost,
#  but with versioning a new version is created and the old one is saved,
#  so you can restore it if needed.