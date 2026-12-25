class Person {
    void show() {
        System.out.println("I am a person");
    }
}

class Student extends Person {
    @Override
    void show() {
        System.out.println("I am a student");
    }
}

public class day21Main {
    public static void main(String[] args) {
        Student s1 = new Student();
        s1.show();
    }
}