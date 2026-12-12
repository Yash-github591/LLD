package appenders;

import core.LogAppender;
import core.LogFormatter;
import core.LogLevel;
import core.LogMessage;
import formatters.SimpleFormatter;
import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.SQLException;
import java.sql.Timestamp;

/**
 * Appender that writes log messages to a relational database table.
 */
public class DatabaseAppender implements LogAppender {
    private LogLevel level;
    private LogFormatter formatter;
    private Connection connection;
    private final String tableName;
    private PreparedStatement insertStatement;

    public DatabaseAppender(String tableName) {
        this(tableName, LogLevel.DEBUG);
    }

    public DatabaseAppender(String tableName, LogLevel level) {
        this.tableName = tableName;
        this.level = level;
        this.formatter = new SimpleFormatter();
        this.connection = null;
    }

    public void setConnection(Connection connection) {
        this.connection = connection;
        initializeStatement();
    }

    private void initializeStatement() {
        if (connection == null) return;
        try {
            String sql = "INSERT INTO " + tableName + " (timestamp, level, message, source) VALUES (?, ?, ?, ?)";
            this.insertStatement = connection.prepareStatement(sql);
        } catch (SQLException e) {
            System.err.println("Failed to prepare SQL statement: " + e.getMessage());
        }
    }

    @Override
    public synchronized void append(LogMessage message) {
        if (!isEnabled(message.getLevel()) || connection == null || insertStatement == null) {
            return;
        }
        try {
            insertStatement.setTimestamp(1, Timestamp.from(message.getTimestamp()));
            insertStatement.setString(2, message.getLevel().toString());
            insertStatement.setString(3, message.getMessage());
            insertStatement.setString(4, message.getSource());
            insertStatement.executeUpdate();
        } catch (SQLException e) {
            System.err.println("Failed to write to database: " + e.getMessage());
        }
    }

    @Override
    public void setLevel(LogLevel level) { this.level = level; }

    @Override
    public LogLevel getLevel() { return level; }

    @Override
    public boolean isEnabled(LogLevel level) { return level.isGreaterOrEqual(this.level); }

    @Override
    public void setFormatter(LogFormatter formatter) { this.formatter = formatter; }

    @Override
    public LogFormatter getFormatter() { return formatter; }

    public String getTableName() { return tableName; }

    public void close() {
        try {
            if (insertStatement != null) insertStatement.close();
            if (connection != null) connection.close();
        } catch (SQLException e) {
            System.err.println("Failed to close database resources: " + e.getMessage());
        }
    }
}
