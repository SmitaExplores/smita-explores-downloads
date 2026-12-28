// Put this at the start of any script that creates test data.
// It stops the script if this org is not a sandbox. (A free practice org is not a sandbox either.)
// Practise in a sandbox. Never run test data scripts in production.
Organization org = [SELECT IsSandbox FROM Organization LIMIT 1];
if (!org.IsSandbox) {
    throw new IllegalArgumentException('Stop! This is not a sandbox.');
}
System.debug('This is a sandbox. Safe to create test data.');
