public class employees
{
    String name;
    double salary;

    Employee(String name, double salary) {
        this.name = name;
        this.salary = salary;
    }

    public static void main(String[] args) {
        Employee emp1 = new Employee("Aman", 55000.0);

        System.out.println("Employee Name: " + emp1.name);
        System.out.println("Employee Salary: " + emp1.salary);
    }
}
