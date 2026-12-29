const userProfile = {
    name : 'William',
    age : 28,
    married : 'not married',
    isSearching : true,
    hobbies: [
        'outdoor games',
        'video games',
        'learning programming',
        'meeting new people'
    ],
    greet : function () {
        return `My name is ${this.name} and i am ${this.age}. I am ${this.married} and ${this.isSearching}
        My hobbies are ${this.hobbies} and i love them.`;
    }
}

console.log(userProfile.greet());
