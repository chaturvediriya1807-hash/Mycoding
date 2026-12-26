class Employee 
{
    public void display(String name)
    {
        System.out.println("Name is: "+ name);
    }

     class Manager{
        void display(){

        }
    }

    public class mainn
    {
        public static void main(String[] args)
        {
            Employee e = new Manager();
            e.display();
        }
    }
      
}