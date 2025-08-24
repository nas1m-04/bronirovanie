
### Талаботи система

- Python 3.7+ 
- SQLite3
- smtplib (барои email)

### Қадамҳои насбкунӣ

1. **Оғози базаи маълумот**:
```bash
python database/Data_user_brones.py
```

2. **Иҷрои барнома**:
```bash
python main.py
```

### Email
Дар `services/RoomBookingSystem.py`:
```python
smtp_username = "your-email@gmail.com"
smtp_password = "your-app-password"
```

### Базаи маълумот
Дар `database/Data_user_brones.py`:
```python
db = sqlite3.connect('apartments.db')
```
