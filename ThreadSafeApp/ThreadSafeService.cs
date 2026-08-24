

namespace ThreadSafeApp;

public class ThreadSafeService
{
    string _name = "Hello";

    public async Task<string> SayHello(string name)
    {
        
        _name = name;
        await Task.Delay(Random.Shared.Next(50, 300));
        
        return $"Hello, {_name}!";
    }
}