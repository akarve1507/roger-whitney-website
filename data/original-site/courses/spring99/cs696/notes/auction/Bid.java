import java.io.Serializable;
import net.jini.core.transaction.server.ServerTransaction;
import net.jini.core.transaction.server.TransactionManager;

public class Bid implements Serializable
	{
	public ServerTransaction bidTransaction;
	public int data;
	
	public Bid( TransactionManager clerk, long id, int bidInfo )
		{
		bidTransaction = new ServerTransaction( clerk, id );
		data = bidInfo;
		}
	}