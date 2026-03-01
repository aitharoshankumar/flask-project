#python environment 
root@ip-172-31-23-83:~/flask-project# source .venv/bin/activate
(.venv) root@ip-172-31-23-83:~/flask-project#
#Create a SECRET_KEY and JWT_SECRET_KEY for database 
  one for SECRET_KEY and  JWT_SECRET_KEY
  command -> python3 -c "import secrets; print(secrets.token_hex(32))"

#check is there errors 
root@ip-172-31-23-83:~/flask-project# python -c "import app; import app.models; print('IMPORT OK')"
IMPORT OK
#run python
root@ip-172-31-23-83:~/flask-project# python run.py
#register for email and pass
curl -X POST http://127.0.0.1:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"admin@test.com","password":"1234"}'
     

<img width="940" height="479" alt="image" src="https://github.com/user-attachments/assets/118e18fd-9b10-4caa-afdb-c15987839d94" />

<img width="940" height="467" alt="image" src="https://github.com/user-attachments/assets/f7987b4b-bde8-4493-b427-99d2e09ea19b" />

<img width="940" height="467" alt="image" src="https://github.com/user-attachments/assets/9916f8bd-83ef-45cb-8f3b-4e897cefbd69" />

<img width="940" height="469" alt="image" src="https://github.com/user-attachments/assets/42d6be09-c3f3-4af8-86d5-8e24f8141441" />

<img width="940" height="491" alt="image" src="https://github.com/user-attachments/assets/8ff23881-32e8-4baa-b66c-6e920a4cbcfd" />
<img width="940" height="467" alt="image" src="https://github.com/user-attachments/assets/52660d28-83b7-42e4-85e0-624346855aae" />
