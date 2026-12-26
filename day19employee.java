class Employee {

    Employee() {
        System.out.println("No details provided");
    }

    Employee(String name) {
        System.out.println("Name: " + name);
    }

    Employee(String name, int marks) {
        System.out.println("Name: " + name);
        System.out.println("Marks: " + marks);
    }
}

public class day19employee {

    public static void main(String[] args) {

        Employee e1 = new Employee();
        Employee e2 = new Employee("Riya");
        Employee e3 = new Employee("Riya", 30000);
    }
}