class Person
{
    void displayName()
    {
        System.out.println("person is teaching");
    }
}

class Student extends Person{
    void showMarks()
    {
        System.out.println("Student is studying");
    }
}

public class day20Person
{
    public static void main(String[] args)
    {
        Student s1 = new Student();

        s1.displayName();
        s1.showMarks();
    }
}