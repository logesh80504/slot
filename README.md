# Ex04 Time Table
## Date:18/12/26

## AIM
To write a html webpage page to display your slot timetable.

## ALGORITHM
### STEP 1
Create a Django-admin Interface.

### STEP 2
Create an App inside the Django project.

### STEP 2
Create a static folder uder the created App and insert HTML code.

### STEP 3
Create a simple table using ```<table>``` tag in html with the relevant attributes.

### STEP 4
Add rows using ```<tr>``` tag.

### STEP 5
Add your course schedule using ```<td>``` tag.

### STEP 6
Execute the program using runserver command.

## PROGRAM
```
<!DOCTYPE html>
<html>
<head>
    <title>Timetable</title>
</head>
<body>
    <h3>SLOT TIME TABLE - logesh s (26019011)</h3>
    <table border="1" cellpadding="6">
        <tr>
            <th>Day</th>
            <th>8-10</th>
            <th>10-12</th>
            <th>12-1</th>
            <th>1-3</th>
            <th>3-5</th>
        </tr>
        <tr>
            <td>Mon</td>
            <td>19AI414</td>
            <td>19AI414</td>
            <td>LUNCH</td>
            <td>19MA211</td>
            <td>FREE</td>
        </tr>
        <tr>
            <td>Tue</td>
            <td>19AI301</td>
            <td>19CS404</td>
            <td>LUNCH</td>
            <td>19AI305</td>
            <td>19AI402</td>
        </tr>
        <tr>
            <td>Wed</td>
            <td>19CS404</td>
            <td>19MA211</td>
            <td>LUNCH</td>
            <td>FREE</td>
            <td>19AI414</td>
        </tr>
        <tr>
            <td>Thu</td>
            <td>19AI305</td>
            <td>19AI301</td>
            <td>LUNCH</td>
            <td>19CS404</td>
            <td>19MA211</td>
        </tr>
        <tr>
            <td>Fri</td>
            <td>19AI402</td>
            <td>19AI414</td>
            <td>LUNCH</td>
            <td>19AI301</td>
            <td>FREE</td>
        </tr>
    </table>
</body>
</html>
```
## OUTPUT

<img width="1344" height="756" alt="exp 4" src="https://github.com/user-attachments/assets/96addf68-58a4-488f-b4a0-891e00a032e6" />

## RESULT
The program for creating slot timetable using basic HTML tags is executed successfully.
