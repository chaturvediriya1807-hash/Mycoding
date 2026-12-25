class Student {

    Student() {
        System.out.println("Unknown Student");
    }

    Student(String name) {
        System.out.println("Name: " + name);
    }

    Student(String name, int marks) {
        System.out.println("Name: " + name);
        System.out.println("Marks: " + marks);
    }
}

public class day19student {

    public static void main(String[] args) {

        Student s1 = new Student();
        Student s2 = new Student("Riya");
        Student s3 = new Student("Riya", 98);
    }
}