// The acceptance backend and frontend run with the roadblock on
// (ENABLE_ROADBLOCK=true), and the demo:volto profile creates the user picard.
const API_URL = 'http://localhost:55001/plone/++api++';
const USERNAME = 'picard';
const PASSWORD = 'makeitso';

context('Roadblock', () => {
  beforeEach(() => {
    cy.viewport('macbook-16');
  });

  describe('Backend', () => {
    it('Anonymous requests to the API are refused', () => {
      cy.request({ url: `${API_URL}/`, failOnStatusCode: false })
        .its('status')
        .should('eq', 401);
    });

    it('The login endpoint stays open', () => {
      cy.request({ url: `${API_URL}/@site`, failOnStatusCode: false })
        .its('status')
        .should('eq', 200);
    });

    it('picard reaches the API', () => {
      cy.request({
        url: `${API_URL}/`,
        auth: { user: USERNAME, pass: PASSWORD },
      })
        .its('status')
        .should('eq', 200);
    });
  });

  describe('Frontend', () => {
    it('Anonymous visitors are sent to the login form', () => {
      cy.visit('/');
      cy.location('pathname').should('eq', '/login');
      cy.get('#login-form-submit').should('be.visible');
    });

    it('The page asked for is kept for after the login', () => {
      cy.visit('/images');
      cy.location('pathname').should('eq', '/login');
      cy.location('search').should('eq', '?return_url=%2Fimages');
    });

    it('picard logs in and goes back to the page', () => {
      cy.visit('/images');
      cy.get('#login').type(USERNAME);
      cy.get('#password').type(PASSWORD);
      cy.get('#login-form-submit').click();
      cy.location('pathname').should('eq', '/images');
      cy.get('h1.documentFirstHeading').should('contain', 'Images');
    });
  });
});
