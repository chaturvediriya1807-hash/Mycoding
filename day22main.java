class BankAccount 
{
    private int balance;

    BankAccount()
    {
        balance = 1000;
    }
public int getBalance() {
    return balance;
}
}
public class day22main
{
    public static void main(String[] args)
    {
        BankAccount account = new BankAccount();

        System.out.println(account.getBalance());
    }
}