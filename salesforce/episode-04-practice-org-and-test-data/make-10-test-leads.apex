// Makes 10 test leads. For a sandbox or a free Developer Edition org only.
Organization org = [SELECT IsSandbox, OrganizationType FROM Organization LIMIT 1];
if (!org.IsSandbox && org.OrganizationType != 'Developer Edition') {
    throw new IllegalArgumentException('Stop! This is not a test org.');
}
List<Lead> leads = new List<Lead>();
for (Integer i = 1; i <= 10; i++) {
    leads.add(new Lead(
        FirstName = 'Practice', LastName = 'Lead ' + i,
        Company = 'QA2 Company ' + i, Email = 'lead' + i + '@example.com'));
}
insert leads;
System.debug('Test leads made: ' + leads.size());
